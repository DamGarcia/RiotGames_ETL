"""This class will represent the transformation of raw data from the RiotGames API 
into a list of League Player objects"""

from Model.league_player import LeaguePlayer
from Model.data_transformer import LeagueDataTransformer
PLAYER_RETURN_LIMIT = 10

class PlayerExperienceTransformer(LeagueDataTransformer):
    """This class will represent the transformation of raw data from the RiotGames API 
    into a list of League Player objects"""
    # follows a 'Factory Pattern' as it takes raw data and creates a brand new object

    def __init__(self):
        pass

    def transform_input(self, raw_data) -> list[LeaguePlayer]:
        """This method will take the raw data from the RiotGames API
         and transform it into a final format suitable for loading into the database."""
        # we will create a new LeaguePlayer object
        #  and populate its attributes with the transformed data

        response_body = []
        players = raw_data[:PLAYER_RETURN_LIMIT]
        for player in players:
            league_player = LeaguePlayer()

            league_player.puuid = player["puuid"]
            league_player.queue_type = player["queueType"]
            league_player.tier = player["tier"]
            league_player.rank = player["rank"]
            league_player.wins = player["wins"]
            league_player.losses = player["losses"]

            response_body.append(league_player)
        return response_body
