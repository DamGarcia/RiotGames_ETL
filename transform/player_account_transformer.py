"""This class will represent the transformation of raw data from the RiotGames API
that is related to a player's account information into a predefined League Player object,"""

from model.data_transformer import LeagueDataTransformer
from model.league_player import LeaguePlayer

class PlayerAccountTransformer(LeagueDataTransformer):
    """This class will represent the transformation of raw data from the RiotGames API
    that is related to a player's account information into a predefined League Player object,
    which will be the final format for loading into the database."""

    def __init__(self, league_player):
        self.league_player = league_player

    def transform_input(self, raw_data) -> LeaguePlayer:
        """This method will take the raw data from the RiotGames API
         and transform it into a final format suitable for loading into the database."""

        self.league_player.game_name = raw_data.get("gameName")
        self.league_player.tag_line = raw_data.get("tagLine")
        return self.league_player
