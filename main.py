"""This class will run the main function of the ETL process"""
# this is the main entry point for the ETL process
# it will be responsible for orchestrating the entire process

# from Model.league_player import LeaguePlayer
# from Transform.player_queue_transformer import PlayerQueueTransformer
from View.data_request_view import DataRequestView
from Controller.api_data_controller import APIDataController
# from Controller.json_data_controller import JSONDataController

def main():
    """This is the main function of the ETL process."""

    data_request_view = DataRequestView()
    # data_output = data_request_view.request_data("RANKED_SOLO_5x5", "DIAMOND", "I")
    # for data in data_output:
    #     print(data)

    data_output = data_request_view.request_individual_player_data()
    print(data_output)

if __name__ == "__main__":
    main()
