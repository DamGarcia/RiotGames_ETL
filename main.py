"""This class will run the main function of the ETL process"""
# this is the main entry point for the ETL process
# it will be responsible for orchestrating the entire process

from Model.league_player import LeaguePlayer
from View.data_request_view import DataRequestView
from Controller.api_data_controller import APIDataController
# from Controller.json_data_controller import JSONDataController

def main():
    """This is the main function of the ETL process."""

    data_request_view = DataRequestView()
    data_output = data_request_view.request_data("RANKED_SOLO_5x5", "DIAMOND", "I")
    for data in data_output:
        print(data)

    # api_call = APIDataController()
    # jordan_data = LeaguePlayer()
    # jordan_data.puuid = "qA0lgSgiJXGSC0RGik8orm7BrrMXzCp39H_Pa-YQrqY4GoD5eVhB4kWemE4xOt1vMZd8LrUTC0-Lug"
    # data_pull = api_call.pull_champion_data(jordan_data)
    # print(data_pull)
    # print(jordan_data.puuid)

    # json_data = JSONDataController().read_json_file()
    # print(json_data)
if __name__ == "__main__":
    main()
