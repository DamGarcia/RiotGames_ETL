"""This class will represent the transformation of raw data from the RiotGames API 
into a predefined League Player object, 
which will be the final format for loading into the database."""

from Model.league_player import LeaguePlayer
from Model.data_transformer import LeagueDataTransformer

class PlayerExperienceTransformer(LeagueDataTransformer):
    """This class will represent the transformation of raw data from the RiotGames API 
    into a predefined League Player object, 
    which will be the final format for loading into the database."""

    def __init__(self):
        pass

    def transform_input(self, raw_data):
        """This method will take the raw data from the RiotGames API
         and transform it into a final format suitable for loading into the database."""
        # we will create a new LeaguePlayer object
        #  and populate its attributes with the transformed data

        response_body = []

        for data in raw_data:
            league_player = LeaguePlayer()

            league_player.queue_type = data["queueType"]
            league_player.tier = data["tier"]
            league_player.rank = data["rank"]
            league_player.puuid = data["puuid"]

            response_body.append(league_player)
        
        return response_body
