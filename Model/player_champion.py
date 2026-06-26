"""This class will represent the transformed LeaguePlayer data related to a player's champion mastery information"""

from pydantic import BaseModel, ConfigDict

class PlayerChampion(BaseModel):
    """This class will represent the transformed LeaguePlayer data related to a player's champion mastery information"""
    ConfigDict = ConfigDict(extra='ignored')

    champion_id: int
    champion_name: str
    champion_points: int
    champion_level: int
