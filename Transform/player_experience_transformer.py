"""This class will represent the transformation of raw data from the RiotGames API 
into a predefined League Player object, 
which will be the final format for loading into the database."""

from Model.league_player import LeaguePlayer
from Transform.data_transformer import LeagueDataTransformer

class PlayerExperienceTransformer(LeagueDataTransformer):
    """This class will represent the transformation of raw data from the RiotGames API 
    into a predefined League Player object, 
    which will be the final format for loading into the database."""

    def __init__(self):
        league_player = LeaguePlayer()
        self.league_player = league_player

    def transform_input(self, raw_data):
        """This method will take the raw data from the RiotGames API
         and transform it into a final format suitable for loading into the database."""
        # we will create a new LeaguePlayer object
        #  and populate its attributes with the transformed data
        self.league_player.league_id = raw_data.data.get("leagueId")
        self.league_player.puuid = raw_data.data.get("puuid")
        self.league_player.queue_type = raw_data.data.get("queueType")
        self.league_player.tier = raw_data.data.get("tier")
        self.league_player.rank = raw_data.data.get("rank")
        self.league_player.league_points = raw_data.data.get("leaguePoints")
        return self.league_player
