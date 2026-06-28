"""This class will handle the sequencing of the pipeline from extraction to loading"""

from typing import Iterator
from controller import JSONDataController
from controller.api_data_controller import RiotApiConfig
from controller.data_pull_controller import DataPullController
from load.database_connection import DatabaseConnection
from load.database_load import DatabaseLoad
from model.league_player import LeaguePlayer
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


class NullError(Exception):
    """This class is a Null Error exception that will be used in the DataPullController class"""
    pass

class PipelineFacade:
    """This class will handle the sequencing of the pipeline from extraction to loading"""
    def __init__(self, config: RiotApiConfig, json_data_controller: JSONDataController, data_loader: DatabaseLoad) -> None:
        self.connection = DatabaseConnection()
        self.data_controller = DataPullController(config, json_data_controller)
        self.data_loader = data_loader

    def run(self, queue: str, tier: str, division: str) -> None:
        """This function will run the pipeline from extraction to loading"""
        # Extraction methods come first -- The data calls will come from the DataPullCOntroller
        # within those methods, they will handle the transformation of data and include dependency checks
        # Need to sequence the order of API calls <-- already managed in DataPullController
        # After all data is returned, the connection needs to be initiated
        # then the loading queries will need to be run
        logger.info(f"Starting Pipeline...")
        league_players = self.data_controller.pull_all_data(queue, tier, division) # assuming a LeaguePlayer object was returned

        if league_players:
            players = PipelineFacade.helper_method(league_players)
            with self.connection: # automatically calls __enter__ and __exit__
                for player in players:
                    player_dump = player.model_dump()
                    self.data_loader.load_league_players(player_dump)
        logger.info(f"Finished Pipeline...")


    @staticmethod # belongs to the CLASS itself, not to an INDIVIDUAL INSTANCE -- don't need to call with self
    def helper_method(response_body: list[LeaguePlayer]) -> Iterator[LeaguePlayer]: # Iterator[dict] is the return type when using 'yield'
        # - can still benefit from explicit type hinting
        """This function will parse a list of LeaguePlayer objects and pass them individually to the database"""

        if not isinstance(response_body, list):
            raise TypeError("Response is not a list")

        for player in response_body:
            try:
                # _ = player.puuid == the method is a schema checkpoint and if it doesn't exist, fires AttributeError
                # verifying properties using Object attribute dot-notation | safely checks whether a property exists
                _ = player.puuid
                _ = player.queue_type
                _ = player.tier
                _ = player.division
                _ = player.wins
                _ = player.losses
                _ = player.game_name
                _ = player.tag_line

                if hasattr(player, 'champions') and player.champions:
                    for champ in player.champions:
                        _ = champ.champion_id
                        _ = champ.champion_name
                        _ = champ.champion_points
                        _ = champ.champion_level
                else:
                    raise NullError(f"There are no champions found for player: {player.game_name}")

                yield player
                # 'yield' is automatically considered a 'generator' --> the return type affirms the function produces one dict at a time
            except (AttributeError, KeyError, NullError) as e:
                print(f"Validation failed for player record: {e}")
