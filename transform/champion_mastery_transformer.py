"""This class will represent the transformation of raw data from the RiotGames API
related to a player's champion mastery information
and enriching an existing League Player object"""

import logging
from model.data_transformer import DataTransformer
from model.league_player import LeaguePlayer
from model.player_champion import PlayerChampion

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)
CHAMP_LIST_LIMIT = 10

class ChampionMasteryTransformer(DataTransformer):
    """This class will represent the enrichment of an existing League Player object"""
    # Follows an 'Enrichment Pattern' as it takes an existing object and adds to it

    def transform_input(self, raw_data: list, target_object: LeaguePlayer | None = None) -> LeaguePlayer | None:
        """This method will transform raw data to enhance an existing League Player object"""
        if not target_object:
            logger.warning("PlayerChampionTransformer received an empty target_object.")
            return target_object

        if raw_data:
            champ_list = raw_data[:CHAMP_LIST_LIMIT]
            for champ in champ_list:
                player_champion = PlayerChampion(**champ) # unpacking each 'champ' to instantiate and validate it with its object dictionary
                target_object.champions.append(player_champion)
        return target_object
