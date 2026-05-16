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
