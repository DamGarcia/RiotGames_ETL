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
        # we are using None as a default to mean 'not popoulated yet'
        self.league_id = None
        self.puuid = None
        self.queue_type = None
        self.tier = None
        self.rank = None
        self.league_points = 0
        self.champion_id = None
        self.champion_points = 0
        self.champion_level = 0
        self.game_name = None
        self.tag_line = None

    def __str__(self):
        return "\n".join([
            f"League ID: {self.league_id}",
            f"PUUID: {self.puuid}",
            f"Queue Type: {self.queue_type}",
            f"Tier: {self.tier}",
            f"Rank: {self.rank}",
            f"League Points: {self.league_points}",
            f"Champion ID: {self.champion_id}",
            f"Champion Points: {self.champion_points}",
            f"Champion Level: {self.champion_level}",
            f"Game Name: {self.game_name}",
            f"Tag Line: {self.tag_line}"
        ])
