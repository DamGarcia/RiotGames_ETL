"""This class will represent the coordination of the data pulling process from the RiotGames API,
and the transformation of that data into a final format suitable for loading into the database."""
import os

import requests
from Transform.player_experience_transformer import PlayerExperienceTransformer
from Transform.champion_mastery_transformer import ChampionMasteryTransformer
from Transform.player_account_transformer import PlayerAccountTransformer
from dotenv import load_dotenv

load_dotenv()

class ApiDataController:
    """This class will represent the coordination of the data pulling process from the RiotGames API,
    and the transformation of that data into a final format suitable for loading into the database."""

    def __init__(self):
        self.player_experience_transformer = PlayerExperienceTransformer()
        self.champion_mastery_transformer = ChampionMasteryTransformer(self.player_experience_transformer.league_player)
        self.player_account_transformer = PlayerAccountTransformer(self.player_experience_transformer.league_player)
        self.api_key = os.environ
        # need to figure out how to initialize the transformers here

# This class should be responsible for calling the HTTP methods
# The data being pulled in from these different endpoints will need to be in sequence
# 1. Pull in PlayerExperience data -- this is where we get to the leagueId and puuid
# 2. Pull in ChampionMastery data -- this is where we get the champ info for a player
# 3. Pull in PlayerAccount data -- this is where we get gameName and tagLine
# 4. the data will be collected into a send method
#  that gives DataMergeTransformer the data

    def pull_player_experience_data(self, queue, tier, division):
        """This method will pull in the player experience data from the RiotGames API."""
        # this method will retrieve the necessary key fields
        # these fields will be used to pull the rest of the data
        # This starts the build for the LeaguePlayer object
        response = requests.get(f"https://na1.api.riotgames.com/lol/league-exp/v4/entries/{queue}/{tier}/{division}?api_key={self.api_key}", timeout=10)
        if response.status_code == 200:
            raw_data = response.json()
            league_player = self.player_experience_transformer.transform_input(raw_data)
        else:
            print(f"Error pulling player experience data: {response.status_code}")
            return None

        return league_player

    def pull_champion_mastery_data(self, league_player):
        """This method will pull in the champion mastery data from the RiotGames API."""
        # this method will use the puuid and leagueId to pull in the champion mastery data
        response = requests.get(f"https://na1.api.riotgames.com/lol/champion-mastery/v4/champion-masteries/by-puuid/{league_player.puuid}?api_key={self.api_key}", timeout=10)
        if response.status_code == 200:
            raw_data = response.json()
            # this is where we will transform the champion mastery data and add it to the league_player object
            # we will need to create a new transformer for this
            champion_mastery_transformer = ChampionMasteryTransformer(league_player)
            league_player = champion_mastery_transformer.transform_input(raw_data)
        else:
            print(f"Error pulling champion mastery data: {response.status_code}")
            return None

        return league_player

    def pull_player_account_data(self, league_player):
        """This method will pull in the player account data from the RiotGames API."""
        # this method will use the puuid to pull in the player account data
        response = requests.get(f"https://americas.api.riotgames.com/riot/account/v1/accounts/by-puuid/{league_player.puuid}?api_key={self.api_key}", timeout=10)
        if response.status_code == 200:
            raw_data = response.json()
            # this is where we will transform the player account data and add it to the league_player object
            # we will need to create a new transformer for this
            player_account_transformer = PlayerAccountTransformer(league_player)
            league_player = player_account_transformer.transform_input(raw_data)
        else:
            print(f"Error pulling player account data: {response.status_code}")
            return None

        return league_player
