"""This class will represent the merging of data from the multiple endpoints
 of the RiotGames API into a single League Player object,
which will be the final format for loading into the database."""

from Transform.data_transformer import LeagueDataTransformer

class DataMergeTransformer(LeagueDataTransformer):
    """This class will represent the merging of data from the multiple endpoints
     of the RiotGames API into a single League Player object,
    which will be the final format for loading into the database."""

    def __init__(self, player_experience, champion_mastery, player_account):
        self.player_experience = player_experience
        self.champion_mastery = champion_mastery
        self.player_account = player_account

    def transform_input(self, raw_data):
        """This method will take the raw data from the RiotGames API
         and transform it into a final format suitable for loading into the database."""
