"""This class will represent a player's league information, 
including their league data and other relevant information."""

class LeaguePlayer:
    """This class will represent a player's league information, 
    including their league data and other relevant information."""

    def __init__(self):
        # this object will start empty as the data will first need to be transformed
        # the transform layer will handle the transformation
        # it will then instantiate this class with the transformed data
        # the variables will be the desired final format for the database
        # we are using None as a default
        self.puuid = None
        self.queue_type = None
        self.tier = None
        self.rank = None
        self.wins = 0
        self.losses = 0
        self.game_name = None
        self.tag_line = None
        self.champions = []

    def __str__(self):
        return "\n".join([
            f"PUUID: {self.puuid}",
            f"Queue Type: {self.queue_type}",
            f"Tier: {self.tier}",
            f"Rank: {self.rank}",
            f"Game Name: {self.game_name}",
            f"Tag Line: {self.tag_line}",
            f"Champions: \n{"\n".join(map(str,self.champions))}"
        ])
