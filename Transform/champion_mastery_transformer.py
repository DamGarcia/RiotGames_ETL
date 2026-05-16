"""This class will represent the transformation of raw data from the RiotGames API
related to a player's champion mastery information into a predefined League Player object"""

from Transform.data_transformer import LeagueDataTransformer

class ChampionMasteryTransformer(LeagueDataTransformer):
    """This class will represent the transformation of raw data from the RiotGames API
    related to a player's champion mastery information into a predefined League Player object"""
    def __init__(self, league_player):
        self.league_player = league_player

    def transform_input(self, raw_data):
        """This method will take the raw data from the RiotGames API
        and transform it into a final format suitable for loading into the database."""
        # we will create a new LeaguePlayer object
        #  and populate its attributes with the transformed data
        self.league_player.champion_id = raw_data.data.get("championId")
        self.league_player.champion_points = raw_data.data.get("championPoints")
        self.league_player.champion_level = raw_data.data.get("championLevel")
        return self.league_player
