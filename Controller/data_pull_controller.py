"""This class will orchestrate user data requests and workflow sequences"""

import logging
from controller.api_data_controller import RiotApiConfig, APIDataController
from controller import JSONDataController
from model.league_player import LeaguePlayer

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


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
        logger.info("Pulling Data for %s and %s and %s", queue, tier, division)

        league_players = self.api_data_controller.pull_player_experience_data(queue, tier, division)

        if league_players is None:
            logger.error("Error pulling player data from %s, %s %s", queue, tier, division)
            return None

        response_body = []
        for player in league_players:
            player_account = self.api_data_controller.pull_player_account_data(player)

            if player_account is not None:
                enriched_player = self.api_data_controller.pull_champion_data(player_account)
                if enriched_player is not None:
                    response_body.append(enriched_player)

        logger.info("Player data pulled successfully")
        return response_body

    # method used for testing
    def pull_individual_data(self) -> LeaguePlayer | None:
        """This method will be used to request a known player's account and enriches it"""
        tag_line = input("Provide User tagLine: ").strip()
        game_name = input("Provide Game Name: ").strip()

        if not tag_line or not game_name:
            logger.warning("Invalid input. Please provide user tagline and game name")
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
