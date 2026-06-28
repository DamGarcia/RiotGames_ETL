"""This class will transform Champion Information read from the champions.JSON file
The data will enrich an existing LeaguePlayer's champions list"""

import logging

from model.data_transformer import DataTransformer
from model.league_player import LeaguePlayer

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

class ChampionInformationTransformer(DataTransformer):
    """This class will transform Champion Information read from the champions.JSON file"""

    def transform_input(self, raw_data: dict[int, str], target_object: LeaguePlayer | None = None) -> LeaguePlayer | None:
        """This method will enhance an existing LeaguePlayer object with information from the champions.JSON file"""
        if not target_object:
            logger.warning("PlayerChampionTransformer received an empty target_object.")
            return target_object

        if raw_data:
            for player_champion in target_object.champions:
                current_id = int(player_champion.champion_id)
                player_champion.champion_name = raw_data.get(current_id, "Unknown Champion")

        logger.info("Player Champion Information Transformed Successfully")
        return target_object

        # # Champion ID is within the riot JSON structure's 'data' level
        # # which opens that layer to then access the champion id in the form of "key": == current_id
        # # {
        # #     "type": "champion",
        # #     "format": "standAloneComplex",
        # #     "version": "14.x.x",
        # #     "data": {
        # #         "Aatrox": {"key": "266", "name": "Aatrox", ...},
        # #         "Ahri": {"key": "103", "name": "Ahri", ...}
        # #     }
        # # }

        # riot_json = lookup_dict.get("data", {}) if lookup_dict else {} # the default of the variable will always be {} (a dict)

        # if riot_json:
        #     for player_champion in target_object.champions:
        #         current_id = str(player_champion.champion_id)

        #         for champ_metadata in riot_json.values():
        #             if champ_metadata.get("key") == current_id:
        #                 player_champion.champion_name = champ_metadata.get("name", "Unknown Champion")
        #                 # using .get notation safely handles the possibility of a key being missing
        #                 break
        # return target_object

        # print(type(raw_data))
        # print(list(raw_data.items())[:2])
        # print(list(raw_data.keys()))
        # print(list(raw_data["data"].items())[:2])
        # print(list(raw_data["data"]))
        # print(list(raw_data["data"].values()))
