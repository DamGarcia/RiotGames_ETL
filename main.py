"""This class will run the main function of the ETL process"""
# this is the main entry point for the ETL process
# it will be responsible for orchestrating the entire process

from View.data_request_view import DataRequestView

def main():
    """This is the main function of the ETL process."""

    data_request_view = DataRequestView()
    data_output = data_request_view.request_data("RANKED_SOLO_5x5", "DIAMOND", "I")


if __name__ == "__main__":
    main()
