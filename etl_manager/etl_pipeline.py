"""This class will handle the sequencing of the pipeline from extraction to loading"""
from controller.api_data_controller import RiotApiConfig
from controller.data_pull_controller import DataPullController
from controller import JSONDataController
from load.database_connection import DatabaseConnection

class ETLPipeline:
    """This class will handle the sequencing of the pipeline from extraction to loading"""
    def __init__(self, config: RiotApiConfig, json_data_controller: JSONDataController):
        self.connection = DatabaseConnection()
        self.data_controller = DataPullController(config, json_data_controller)

    def run_etl_pipeline(self) -> None:
        """This function will run the pipeline from extraction to loading"""
