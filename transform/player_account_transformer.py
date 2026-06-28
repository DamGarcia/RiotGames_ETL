"""This class will represent the transformation of raw data from the RiotGames API
that is related to a player's account information into a predefined League Player object,"""

import logging
from model.data_transformer import DataTransformer
from model.league_player import LeaguePlayer

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

class PlayerAccountTransformer(DataTransformer):
    """This class will represent the transformation of raw data from the RiotGames API
    that is related to a player's account information into a predefined League Player object,
    which will be the final format for loading into the database."""
    # Follows an 'Enrichment Pattern' as it takes an existing object and adds to it

    def transform_input(self, raw_data: dict, target_object: LeaguePlayer = None) -> LeaguePlayer | None:
        """This method will take the raw data from the RiotGames API
         and transform it into a final format suitable for loading into the database."""
        if not target_object:
            logger.warning("PlayerAccountTransformer returned an empty target_object")

        if raw_data:
            target_object.game_name = raw_data["gameName"]
            target_object.tag_line = raw_data["tagLine"]
        else:
            logger.info("No Player Account data available for player: %s", getattr(target_object, "puuid" ,"Unknown"))

        logger.info("Player Account Data Transformed")
        return target_object
