"""This class will represent a player's league information, 
including their league data and other relevant information."""

from pydantic import BaseModel, ConfigDict
from model.player_champion import PlayerChampion


class LeaguePlayer(BaseModel):
    """This class creates a BaseModel in the form of a dictionary"""
    # tell Pydantic to ignore any extra attributes passed to the constructor
    model_config = ConfigDict(extra='ignore')

    puuid: str | None = None
    queue_type: str | None = None
    tier: str | None = None
    division: str | None = None
    wins: int | None = None
    losses: int |None = None
    game_name: str | None = None
    tag_line: str | None = None
    champions: list[PlayerChampion] = [] # will default to an empty collection
