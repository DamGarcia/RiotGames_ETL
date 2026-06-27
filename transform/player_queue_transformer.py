"""This class will represent the transformation of queue data for a specific player
from the RiotGames API"""

import logging
from model.data_transformer import DataTransformer
from model.league_player import LeaguePlayer

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

class PlayerQueueTransformer(DataTransformer):
    """This class will represent the enrichment an existing League Player object"""
    # Follows an 'Enrichment Pattern' as it takes an existing object and adds to it

    def transform_input(self, raw_data: list, target_object: LeaguePlayer | None = None) -> LeaguePlayer | None:
        """This function will transform the raw queue data into an appropriate data object"""
        if not target_object:
            logger.warning("PlayerQueueTransformer received an empty target_object.")
            return target_object

        # checks for empty arrays from unranked players
        if raw_data and len(raw_data) > 0:
            target_object.queue_type = raw_data[0].get("queue_type")
            target_object.tier = raw_data[0].get("tier")
            target_object.rank = raw_data[0].get("rank")
        else:
            logger.info("No queue data available for player: %s", getattr(target_object, "puuid", "Unknown"))

        return target_object
