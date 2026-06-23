"""This class will handle the sequencing of the pipeline from extraction to loading"""

from load.database_connection import DatabaseConnection
from controller.data_pull_controller import DataPullController

class ETLPipeline:
    """This class will handle the sequencing of the pipeline from extraction to loading"""
    def __init__(self):
        self.connection = DatabaseConnection()
        self.data_controller = DataPullController()

    def run_etl_pipeline(self) -> None:
        """This function will run the pipeline from extraction to loading"""
