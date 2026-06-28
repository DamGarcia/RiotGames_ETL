"""This class will represent the transformed LeaguePlayer data related to a player's champion mastery information"""

from pydantic import BaseModel, ConfigDict

ConfigDict = ConfigDict(extra='ignore')

class PlayerChampion(BaseModel):
    """This class will represent the transformed LeaguePlayer data related to a player's champion mastery information"""

    champion_id: int
    champion_name: str | None = None
    champion_points: int
    champion_level: int
