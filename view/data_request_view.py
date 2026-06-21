"""This class will allow the User to request data from the RiotGames API
it will call the APIDataController to pull in data based on requested parameters.
This class will essentially be the 'Go' button for Users to interact with"""

from controller.api_data_controller import APIDataController
from model.league_player import LeaguePlayer

class DataRequestView:
    """This class will represent the User requesting data from the RiotGames API"""
    def __init__(self):
        self.api_data_controller = APIDataController()

    def request_all_data(self, queue, tier, division):
        # The data being pulled in from these different endpoints will need to be in sequence
        # 1. Pull in PlayerExperience data -- this is where we get to the leagueId and puuid
        # 2. Pull in PlayerAccount data -- this is where we get gameName and tagLine
        # 3. Pull in ChampionMastery data -- this is where we get the champ info for a player
        # 4. the data will be collected into a send method
        #  that gives DataMergeTransformer the data
        """This method will be called by the User to request data from the RiotGames API."""
        league_players = self.api_data_controller.pull_player_experience_data(queue, tier, division)

        response_body = []
        if league_players is not None:
            for player in league_players:
                summoner = self.api_data_controller.pull_player_account_data(player)
                if summoner is not None:
                    summoner = self.api_data_controller.pull_champion_data(player)
                    response_body.append(summoner)
        else:
            print("Error pulling player experience data. Cannot proceed with data request.")
            return None

        return response_body

    def request_individual_player_data(self) -> LeaguePlayer:
        """This method will be used to request a known player's account"""
        # ask User for player tagLine and gameName
        # use the tagLine and gameName to retrieve the puuid
        # use the puuid to retrieve player experience data
        # retrieve player account data
        # retrieve player champion data
        tag_line = input("Provide User tagLine: ")
        game_name = input("Provide Game Name: ")

        league_player = LeaguePlayer()
        if tag_line and game_name != "":
            league_player.tag_line = tag_line
            league_player.game_name = game_name
        league_player = self.api_data_controller.pull_player_account_data_by_riot_id(league_player)

        if league_player is not LeaguePlayer:
            league_player = self.api_data_controller.pull_player_account_data(league_player)
            league_player = self.api_data_controller.pull_champion_data(league_player)
            league_player = self.api_data_controller.pull_player_queue_data(league_player)
        return league_player
