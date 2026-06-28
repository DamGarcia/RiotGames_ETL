"""This class will handle raw HTTP API calls and error wrapping"""

import os
import logging
import requests
from dotenv import load_dotenv  # this import allows the user to create an .env variable

from model.league_player import LeaguePlayer
from transform.champion_information_transformer import ChampionInformationTransformer
from transform.player_experience_transformer import PlayerExperienceTransformer
from transform.champion_mastery_transformer import ChampionMasteryTransformer
from transform.player_account_transformer import PlayerAccountTransformer
from transform.player_queue_transformer import PlayerQueueTransformer
from controller.json_data_controller import JSONDataController

load_dotenv()  # loads the .env variables -- auto enables os.getenv()
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO) # sets the minimum severity | DEBUG, INFO, WARNING, ERROR, CRITICAL
# configs the root logger in order to switch on the logging system


class TransformerRegistry:
    """Holds all data enrichment transformers"""

    def __init__(self):
        self.player_experience_transformer = PlayerExperienceTransformer()
        self.player_queue_transformer = PlayerQueueTransformer()
        self.player_account_transformer = PlayerAccountTransformer()
        self.champion_mastery_transformer = ChampionMasteryTransformer()
        self.champion_information_transformer = ChampionInformationTransformer()


class RiotApiConfig:
    """Handles authentication and headers for the Riot API"""

    def __init__(self):
        api_key = os.getenv("API_KEY")  # retrieves the named Key
        if api_key is None:
            raise ValueError("Environment variable API_KEY is not set")
        self.headers = {"X-Riot-Token": api_key}  # sets the named Key to the matching Header from the Riot API


class APIDataController:
    """Sequences the data pulling process from the RiotGames API and
    handles 'stateless' data enrichment mapping via transformers"""

    def __init__(self, config: RiotApiConfig, json_data_controller: JSONDataController):

        # enables the grouped transformers -- cleaning up the API class
        self.config = config
        self.transformers = TransformerRegistry()
        self.json_data_controller = json_data_controller

    def pull_player_experience_data(self, queue: str, tier: str, division: str) -> list[LeaguePlayer] | None:
        """This method will pull in the player experience data from the RiotGames API."""
        url = f"https://na1.api.riotgames.com/lol/league-exp/v4/entries/{queue}/{tier}/{division}?page=1"
        params = {"page": 1}
        # this method will retrieve the necessary key fields
        # these fields will be used to pull the rest of the data
        # This starts the build for the LeaguePlayer object

        raw_data = self._make_request(url, params=params)
        # explicitly verifying that the value is a list before passing to the transformer
        if isinstance(raw_data, list):
            return self.transformers.player_experience_transformer.transform_input(raw_data)
        return None

    def pull_player_account_data(self, league_player: LeaguePlayer) -> LeaguePlayer | None:
        """This method will pull in the player account data from the RiotGames API."""
        # this method will use the puuid to pull in the player account data
        url = f"https://americas.api.riotgames.com/riot/account/v1/accounts/by-puuid/{league_player.puuid}"

        raw_data = self._make_request(url)
        if isinstance(raw_data, dict):
            return self.transformers.player_account_transformer.transform_input(raw_data, target_object=league_player)
        return None

    def pull_champion_data(self, league_player: LeaguePlayer) -> LeaguePlayer | None:
        """This method will pull in the champion mastery data from the RiotGames API."""
        url = f"https://na1.api.riotgames.com/lol/champion-mastery/v4/champion-masteries/by-puuid/{league_player.puuid}/top"
        params = {"count": 10}
        # this method will use the puuid and leagueId to pull in the champion mastery data

        raw_data = self._make_request(url, params=params)

        if isinstance(raw_data, list):
            self.transformers.champion_mastery_transformer.transform_input(raw_data, target_object=league_player)
            champion_lookup_dict = self.json_data_controller.read_json_file()

            if champion_lookup_dict is not None:
                logger.info("Starting Champion Information Transformation")
                self.transformers.champion_information_transformer.transform_input(
                    champion_lookup_dict, target_object=league_player
                    )
            return league_player
        return None

    def pull_player_queue_data(self, league_player: LeaguePlayer) -> LeaguePlayer | None:
        """This method will pull in the queue data from the RiotGames API."""
        # this method will use the puuid to pull in the player's queue data
        url = f"https://na1.api.riotgames.com/lol/league/v4/entries/by-puuid/{league_player.puuid}"

        raw_data = self._make_request(url)
        if isinstance(raw_data, list):
            return self.transformers.player_queue_transformer.transform_input(raw_data, target_object=league_player)
        return None

    # method used for testing
    def pull_player_account_data_by_riot_id(self, search_data: dict) -> dict | None:
        """Utilizing the player's Riot ID to pull in the player account data from the RiotGames API."""
        game_name = search_data.get("gameName")
        tag_line = search_data.get("tagLine")
        url = f"https://americas.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{game_name}/{tag_line}"

        raw_data = self._make_request(url)
        if isinstance(raw_data, dict):
            return raw_data  # formats the return and reads it as a JSON
        return None



    # adding an underscore prior to the function name indicates a 'private' method
    # adding '- None' makes it optional
    def _make_request(self, url: str, params: dict = None) -> dict | list | None:
        """HTTP request handler with error trapping"""
        # we created this helper method in order to clean up our other methods which have similar logic

        try:
            response = requests.get(url, params=params, headers=self.config.headers, timeout=10)
            if response.status_code == 200:
                return response.json()

            logger.error("API Error: URL %s return status %s", url, response.status_code)
        except (AttributeError, TypeError) as error:
            logger.error("Data processing error: %s", error, exc_info=True)  # the 'exc_info=True' provides
            # more detailed information about an error
        except requests.exceptions.JSONDecodeError as j:
            logger.error("Invalid JSON response in champion data pull: %s", j)
        except requests.RequestException as e:
            logger.error("Network error in champion data pull: %s", e)

        return None
