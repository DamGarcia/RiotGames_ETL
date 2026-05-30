"""This is the abstract base class for the transformation layer of the league data"""

from abc import ABC, abstractmethod
from Model.league_player import LeaguePlayer

# we import ABC because it stands for Abstract Base Class,
#  which is a way to define a class that cannot be instantiated
# we import abstractmethod because it is a decorator
# that we can use to define abstract methods in our abstract base class

class LeagueDataTransformer(ABC):
    """This class will represent the abstract base class
    for transformation of raw data from the RiotGames API"""

    @abstractmethod
    def transform_input(self, raw_data) -> LeaguePlayer | list[LeaguePlayer]:
        """This method will take the raw data from the RiotGames API
         and transform it into a final format suitable for loading into the database."""
        pass
