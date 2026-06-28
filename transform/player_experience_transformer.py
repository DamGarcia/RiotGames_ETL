"""This class will represent the transformation of raw data from the RiotGames API 
into a list of League Player objects"""

import logging
from pydantic import ValidationError

from model.league_player import LeaguePlayer
from model.data_transformer import DataTransformer

PLAYER_RETURN_LIMIT = 10
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

class PlayerExperienceTransformer(DataTransformer):
    """This class will represent the transformation of raw data from the RiotGames API"""
    # follows a 'Factory Pattern' as it takes raw data and creates a new object

    def transform_input(self, raw_data: list, target_object: LeaguePlayer = None) -> list[LeaguePlayer]:
        """Creates the initial list of League Player objects by transforming the raw API data into"""

        response_body = []
        # slice up the returned champions to our limit
        players = raw_data[:PLAYER_RETURN_LIMIT] if raw_data else []
        for player in players:
            try:
                # enable the dictionary model to statisfy Pydantic validation rules
                player_dict = {
                    "puuid": player.get("puuid"),
                    "queue_type": player.get("queueType"),
                    "tier": player.get("tier"),
                    "division": player.get("rank"),
                    "wins": player.get("wins"),
                    "losses": player.get("losses")
                }
                league_player = LeaguePlayer(**player_dict) # assigns the variable with the dict model
                response_body.append(league_player)
            except ValidationError as e:
                logger.error("Skipping player creation due to invalid data: %s", e)

        logger.info("Created %s League Player objects", len(response_body))
        return response_body
