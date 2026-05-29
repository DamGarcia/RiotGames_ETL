"""This class will run the main function of the ETL process"""
import os

# this is the main entry point for the ETL process
# it will be responsible for orchestrating the entire process

from View.data_request_view import DataRequestView
from Controller.api_data_controller import ApiDataController

def main():
    """This is the main function of the ETL process."""
    # api_data_controller = ApiDataController()
    # api_call = api_data_controller.pull_player_experience_data("RANKED_SOLO_5x5", "DIAMOND", "I")
    # print(api_call)
    # 
    # api_call_2 = api_data_controller.pull_champion_mastery_data(api_call)
    # print(api_call_2)
    # 
    # api_call_3 = api_data_controller.pull_player_account_data(api_call_2)
    # print(api_call_3)

    data_request_view = DataRequestView()
    # data_request_view.request_data("RANKED_SOLO_5x5", "DIAMOND", "I")
    print(data_request_view.request_data(
        "RANKED_SOLO_5x5", "DIAMOND", "I"))

    # from dotenv import load_dotenv
    # 
    # load_dotenv()
    # 
    # print(os.getenv("API_KEY"))

if __name__ == "__main__":
    main()
