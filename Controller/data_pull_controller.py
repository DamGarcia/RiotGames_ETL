"""This class will orchestrate user data requests and workflow sequences"""

from typing import Iterator
import logging
from controller.api_data_controller import RiotApiConfig, APIDataController
from controller import JSONDataController
from model.league_player import LeaguePlayer

logger = logging.getLogger(__name__)

class NullError(Exception):
    """This class is a Null Error exception that will be used in the DataPullController class"""
    pass

class DataPullController:
    """This class will represent the User requesting data from the RiotGames API"""
    def __init__(self, config: RiotApiConfig, json_data_controller: JSONDataController):
        # passing the dependencies downward to the data controller
        self.api_data_controller = APIDataController(config, json_data_controller)

    def pull_all_data(self, queue: str, tier: str, division: str) -> list[LeaguePlayer] | None:
        """Sequentially pulls batch player data, transforms it, and returns a collection"""
        # The data being pulled in from these different endpoints will need to be in sequence
        # 1. Pull in PlayerExperience data -- this is where we get to the leagueId and puuid
        # 2. Pull in PlayerAccount data -- this is where we get gameName and tagLine
        # 3. Pull in ChampionMastery data -- this is where we get the champ info for a player
        # 4. the data will be collected into a send method
        league_players = self.api_data_controller.pull_player_experience_data(queue, tier, division)

        if league_players is None:
            print("Error pulling player data. Cannot proceed with data requested")
            return None

        response_body = []
        for player in league_players:
            player_account = self.api_data_controller.pull_player_account_data(player)

            if player_account is not None:
                enriched_player = self.api_data_controller.pull_champion_data(player)
                if enriched_player is not None:
                    response_body.append(enriched_player)

        return response_body

    def pull_individual_data(self) -> LeaguePlayer | None:
        """This method will be used to request a known player's account and enriches it"""
        tag_line = input("Provide User tagLine: ").strip()
        game_name = input("Provide Game Name: ").strip()

        if not tag_line or not game_name:
            print("Invalid input. Please provide user tagline and game name")
            return None

        search_data = {"gameName": game_name, "tagLine": tag_line}
        account_data = self.api_data_controller.pull_player_account_data_by_riot_id(search_data)

        if account_data is not None:
            player = LeaguePlayer()

            player = self.api_data_controller.transformers.player_account_transformer.transform_input(account_data, target_object=player)

            player = self.api_data_controller.pull_champion_data(player)
            if player is not None:
                player = self.api_data_controller.pull_player_queue_data(player)
                return player

        return None

    @staticmethod
    def helper_method(response_body: list[LeaguePlayer]) -> Iterator[LeaguePlayer]: # Iterator[dict] is the return type when using 'yield'
        # - can still benefit from explicit type hinting
        """This function will parse a list of LeaguePlayer objects and pass them individually to the database"""

        if not isinstance(response_body, list):
            raise TypeError("Response is not a list")

        for player in response_body:
            try:
                # _ = player.puuid == the method is a schema checkpoint and if it doesn't exist, fires AttributeError
                # verifying properties using Object attribute dot-notation | safely checks whether a property exists
                _ = player.puuid
                _ = player.queue_type
                _ = player.tier
                _ = player.game_name
                _ = player.tag_line

                if hasattr(player, 'champions') and player.champions:
                    for champ in player.champions:
                        _ = champ.get("champion_id")
                        _ = champ.get("champion_name")
                        _ = champ.get("champion_points")
                        _ = champ.get("champion_level")
                else:
                    raise NullError(f"There are no champions found for player: {player.game_name}")

                yield player
                # 'yield' is automatically considered a 'generator' --> the return type affirms the function produces one dict at a time
            except (AttributeError, KeyError, NullError) as e:
                print(f"Validation failed for player record: {e}")
