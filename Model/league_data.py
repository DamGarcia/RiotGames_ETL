"""LeagueData class will represent data extracted from the RiotGames API
related to a player's league information."""
# might change this class to be more specific to the data from the endpoint used

class LeagueData:
    """This class will represent the league data for a player, 
    including their league ID, queue type, tier, rank, and other relevant information."""

# data = {
#     # an example of a dictionary (dict - data structure) that might be returned
#     #  from the RiotGames API for a player's league data
#     "leagueId": "12345",
#     "queueType": "RANKED_SOLO_5x5",
#     "tier": "GOLD",
#     "rank": "IV",
#     "puuid": "abcdefg",
#     "leaguePoints": 0,
#     "wins": 0,
#     "losses": 0,
#     "veteran": False,
#     "inactive": False,
#     "freshBlood": False,
#     "hotStreak": False
#     }

def __init__(self, data):
    # using .get() method to safely access the value,
    # providing a default value if the key is not present in the data dictionary
    self.league_id = data.get("leagueId", "")
    self.queue_type = data.get("queueType", "")
    self.tier = data.get("tier", "")
    self.rank = data.get("rank", "")
    self.puuid = data.get("puuid", "")
    self.league_points = data.get("leaguePoints", 0)
    self.wins = data.get("wins", 0)
    self.losses = data.get("losses", 0)
    self.veteran = data.get("veteran", False)
    self.inactive = data.get("inactive", False)
    self.freshBlood = data.get("freshBlood", False)
    self.hotStreak = data.get("hotStreak", False)
