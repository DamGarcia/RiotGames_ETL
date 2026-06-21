"""This class will transform Champion Information read from the champions.JSON file
The data will enrich an existing LeaguePlayer's champions list"""

from model.data_transformer import LeagueDataTransformer
from model.league_player import LeaguePlayer

class ChampionInformationTransformer(LeagueDataTransformer):
    """This class will transform Champion Information read from the champions.JSON file"""
    def __init__(self, league_player):
        self.league_player = league_player

    def transform_input(self, raw_data) -> LeaguePlayer:
        """This method will take the raw data from the RiotGames API
        and transform it into a final format suitable for loading into the database."""

        # print(type(raw_data))
        # print(list(raw_data.items())[:2])
        # print(list(raw_data.keys()))
        # print(list(raw_data["data"].items())[:2])
        # print(list(raw_data["data"]))
        # print(list(raw_data["data"].values()))
        for player_champion in self.league_player.champions:
            champ = raw_data.get(player_champion.champion_id) # using .get notation handles the possibility of a key being missing
            if champ is not None:
                player_champion.champion_name = champ
        return self.league_player
