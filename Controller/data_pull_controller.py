"""This class will allow the User to request data from the RiotGames API
it will call the APIDataController to pull in data based on requested parameters.
This class will essentially be the 'Go' button for Users to interact with"""

from typing import Iterator
from controller.api_data_controller import APIDataController
from model.league_player import LeaguePlayer


class NullError(Exception):
    """This class is a Null Error exception that will be used in the DataPullController class"""
    pass

class DataPullController:
    """This class will represent the User requesting data from the RiotGames API"""
    def __init__(self):
        self.api_data_controller = APIDataController()

    def pull_all_data(self, queue, tier, division):
        # The data being pulled in from these different endpoints will need to be in sequence
        # 1. Pull in PlayerExperience data -- this is where we get to the leagueId and puuid
        # 2. Pull in PlayerAccount data -- this is where we get gameName and tagLine
        # 3. Pull in ChampionMastery data -- this is where we get the champ info for a player
        # 4. the data will be collected into a send method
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

    def pull_individual_data(self) -> LeaguePlayer:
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

    @staticmethod
    def helper_method(response_body: list[dict]) -> Iterator[dict]: # Iterator[dict] is the return type when using 'yield'
        # 'yield' is automatically considered a 'generator' --> the return type affirms the function produces one dict at a time
        """This function will parse a list of LeaguePlayer objects and pass them individually
        in order to be loaded into the database"""
        if not isinstance(response_body, list):
            raise TypeError("Response is not a list")
        for player in response_body:
            try:
                player["puuid"]
                player["queue_type"]
                player["tier"]
                player["game_name"]
                player["tag_line"]
                if player["Champions"]:
                    for champs in player["Champions"]:
                        champs["champion_id"]
                        champs["champion_name"]
                        champs["champion_points"]
                        champs["champion_level"]
                else: raise NullError("There are no champions found")
                yield player
            except (KeyError, NullError) as e:
                print(e)
    # pass in the list of Player objects
    # within a try/except block, I will need to access the specified keys for a player using [] notation
    # because I want to catch a KeyError and log it with the try/except
    # I would then need to check that the player's champ list is not null
    # and each player also has the specified keys for each champion with [] notation
    # finally the yield will be individual player objects passed to the ETLPipeline
