"""This class will represent the transformation of raw data from the RiotGames API
related to a player's champion mastery information into a predefined League Player object"""

from Model.data_transformer import LeagueDataTransformer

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

        for data in raw_data:
            self.league_player.champion_points.append(data["championPoints"])
            self.league_player.champion_id.append(data["championId"])
            self.league_player.champion_level.append(data["championLevel"])
        return self.league_player
