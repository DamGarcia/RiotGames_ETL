"""This class will take a User's request to signal the start of the ETL pipeline"""

from controller.api_data_controller import RiotApiConfig
from controller import JSONDataController
from load.database_connection import DatabaseConnection
from load.database_load import DatabaseLoad
from etl_manager.pipeline_facade import PipelineFacade

def build_pipeline() -> PipelineFacade:
    """Handles the responsibility of injecting dependencies for the pipeline"""
    config = RiotApiConfig()
    json_controller = JSONDataController()
    connection = DatabaseConnection()
    data_loader = DatabaseLoad(connection)
    return PipelineFacade(config, json_controller, data_loader)



def main():
    """The main function that starts the ETL pipeline"""

    pipeline = build_pipeline()

    queue = "RANKED_SOLO_5x5"
    tier = input("Enter tier (e.g. DIAMOND): ").strip().upper()
    division = input("Enter division (e.g. I): ").strip().upper()

    pipeline.run(queue, tier, division)

    # config = RiotApiConfig()
    # json_controller = JSONDataController()
    # data_controller = DataPullController(config, json_controller)
    # data_controller.pull_all_data(queue, tier, division)


if __name__ == "__main__":
    main()
