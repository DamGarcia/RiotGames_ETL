"""LeagueData class will represent data extracted from the RiotGames API
related to a player's league information."""
# might change this class to be more specific to the data from the endpoint used

class LeagueData:
    """This class will represent the league data for a player, 
    including their league ID, queue type, tier, rank, and other relevant information."""


    def __init__(self, data):
        # using .get() method to safely access the value,
        # providing a default value if the key is not present in the data dictionary
        self.data = data or {}
