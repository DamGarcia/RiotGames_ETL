"""This class will represent the transformation of queue data for a specific player
from the RiotGames API"""

from model.data_transformer import LeagueDataTransformer
from model.league_player import LeaguePlayer

class PlayerQueueTransformer(LeagueDataTransformer):
    """This class will represent the transformation of queue data for a specific player"""

    def __init__(self, league_player):
        self.league_player = league_player

    def transform_input(self, raw_data) -> LeaguePlayer:
        """This function will transform the raw queue data into an appropriate data object"""
        if raw_data is not None:
            self.league_player.queue_type = raw_data[0]["queueType"]
            self.league_player.tier = raw_data[0]["tier"]
            self.league_player.rank = raw_data[0]["rank"]
        else:
            print("Error pulling queue data. Cannot proceed with data request.")
        return self.league_player
