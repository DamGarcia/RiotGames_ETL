"""This class will represent the transformed LeaguePlayer data related to a player's champion mastery information"""

class PlayerChampion:
    """This class will represent the transformed LeaguePlayer data related to a player's champion mastery information"""

    def __init__(self, player):
        self.champion_id = player["championId"]
        self.champion_name = None
        self.champion_points = player["championPoints"]
        self.champion_level = player["championLevel"]

    def __repr__(self):
        return "\n".join([
            f"[ Champion ID: {self.champion_id},",
            f"Champion Name: {self.champion_name},",
            f"Champion Points: {self.champion_points},",
            f"Champion Level: {self.champion_level} ]\n"
        ])
