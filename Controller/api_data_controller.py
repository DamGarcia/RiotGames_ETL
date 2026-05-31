"""This class will handle coordination of the data pulling process from the RiotGames API,
and the transformation of that data into a final format suitable for loading into the database."""

import os
import requests
from dotenv import load_dotenv # this import allows the user to create an .env variable

from Transform.champion_information_transformer import ChampionInformationTransformer
from Transform.player_experience_transformer import PlayerExperienceTransformer
from Transform.champion_mastery_transformer import ChampionMasteryTransformer
from Transform.player_account_transformer import PlayerAccountTransformer
from Controller.json_data_controller import JSONDataController

load_dotenv() # loads the .env variables -- auto enables os.getenv()

class APIDataController:
    """This class will represent the coordination of the data pulling process from the RiotGames API,
    and the transformation of that data into a final format suitable for loading into the database."""

    def __init__(self):
        self.player_experience_transformer = PlayerExperienceTransformer()
        self.json_data_controller = JSONDataController()
        self.json_file = self.json_data_controller.read_json_file()
        self.api_key = os.getenv("API_KEY") # retrieves the named Key
        if self.api_key is None:
            raise ValueError("Environment variable API_KEY is not set")
        self.headers = {"X-Riot-Token": self.api_key} # sets the named Key to the matching Header from the Riot API

    def pull_player_experience_data(self, queue, tier, division):
        """This method will pull in the player experience data from the RiotGames API."""
        params = {"page": 1}
        # this method will retrieve the necessary key fields
        # these fields will be used to pull the rest of the data
        # This starts the build for the LeaguePlayer object
        response = requests.get(f"https://na1.api.riotgames.com/lol/league-exp/v4/entries/{queue}/{tier}/{division}?page=1",
                                params=params, headers=self.headers, timeout=10)
        if response.status_code == 200:
            raw_data = response.json()
            league_player = self.player_experience_transformer.transform_input(raw_data)
        else:
            print(f"Error pulling player experience data: {response.status_code}")
            return 0
        return league_player

    def pull_champion_data(self, league_player):
        """This method will pull in the champion mastery data from the RiotGames API."""
        params = {"count": 10}
        # this method will use the puuid and leagueId to pull in the champion mastery data
        response = requests.get(f"https://na1.api.riotgames.com/lol/champion-mastery/v4/champion-masteries/by-puuid/{league_player.puuid}/top",
                                params=params,headers=self.headers, timeout=10)
        # print(response.url)
        # print(response.headers)
        # print(self.api_key)
        if response.status_code == 200:
            raw_data = response.json()
            champion_mastery_transformer = ChampionMasteryTransformer(league_player)
            league_player = champion_mastery_transformer.transform_input(raw_data)
            league_player = ChampionInformationTransformer(league_player).transform_input(self.json_file)
        else:
            print(f"Error pulling champion mastery data: {response.status_code}")
            return 0

        return league_player

    def pull_player_account_data(self, league_player):
        """This method will pull in the player account data from the RiotGames API."""
        # this method will use the puuid to pull in the player account data
        response = requests.get(f"https://americas.api.riotgames.com/riot/account/v1/accounts/by-puuid/{league_player.puuid}",
                                headers=self.headers, timeout=10)
        if response.status_code == 200:
            raw_data = response.json()
            # this is where we will transform the player account data and add it to the league_player object
            player_account_transformer = PlayerAccountTransformer(league_player)
            league_player = player_account_transformer.transform_input(raw_data)
        else:
            print(f"Error pulling player account data: {response.status_code}")
            return 0
        return league_player
