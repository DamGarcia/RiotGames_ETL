"""This class will represent the transformation of raw data from the RiotGames API
related to a player's champion mastery information
and enriching an existing League Player object"""

from Model.data_transformer import LeagueDataTransformer
from Model.league_player import LeaguePlayer
from Model.player_champion import PlayerChampion
CHAMP_LIST_LIMIT = 10

class ChampionMasteryTransformer(LeagueDataTransformer):
    """This class will represent the transformation of raw data from the RiotGames API
    related to a player's champion mastery information into a predefined League Player object"""
    # Follows an 'Enrichment Pattern' as it takes an existing object and adds to it
    def __init__(self, league_player):
        self.league_player = league_player

    def transform_input(self, raw_data) -> LeaguePlayer:
        """This method will take the raw data from the RiotGames API
        and transform it into a final format suitable for loading into the database."""
        # we will create a new LeaguePlayer object
        #  and populate its attributes with the transformed data

        champ_list = raw_data
        for champ in champ_list:
            player_champion = PlayerChampion(champ)
            self.league_player.champions.append(player_champion)
        return self.league_player
