"""This class will represent the merging of data from the RiotGames API.
This class will be used to merge data being pulled in from the ApiDataController
and ultimately transformed into what will be loaded into the database."""

from Controller.api_data_controller import ApiDataController

class DataMergeTransformer:
    """This class will represent the merging of data from the RiotGames API.
    This class will be used to merge data being pulled in from the ApiDataController
    and ultimately transformed into what will be loaded into the database."""

    def __init__(self):
        self.api_data_controller = ApiDataController()

    def merge_data(self, division, tier, queue):
        """This method will merge the data being pulled in from the ApiDataController."""
        # This class will call the HTTP methods
        # Each call will be made in sequence
        # output will be the final format of a LeaguePlayer object
        league_player = self.api_data_controller.pull_player_experience_data(queue, tier, division)
        league_player = self.api_data_controller.pull_champion_mastery_data(league_player)
        league_player = self.api_data_controller.pull_player_account_data(league_player)

        return league_player
