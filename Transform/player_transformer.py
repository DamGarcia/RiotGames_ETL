"""This class will represent the transformation of raw data from the RiotGames API 
into a predefined League Player object, 
which will be the final format for loading into the database."""

from Model.league_player import LeaguePlayer
from Transform.data_transformer import LeagueDataTransformer

class PlayerTransformer(LeagueDataTransformer):
    """This class will represent the transformation of raw data from the RiotGames API 
    into a predefined League Player object, 
    which will be the final format for loading into the database."""

    def transform_input(self, raw_data):
        """This method will take the raw data from the RiotGames API
         and transform it into a final format suitable for loading into the database."""
        # we will create a new LeaguePlayer object
        #  and populate its attributes with the transformed data
        league_player = LeaguePlayer()
        league_player.league_id = raw_data["leagueId"]
        league_player.queue_type = raw_data["queueType"]
        league_player.tier = raw_data["tier"]
        league_player.rank = raw_data["rank"]
        league_player.league_points = raw_data["leaguePoints"]
        return league_player
