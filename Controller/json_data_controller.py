"""This class will allow the program to read from a given JSON file
which contains more detailed Champion information
and will enrich an existing LeaguePlayer object"""
import json

class JSONDataController:
    """This class will allow the program to read from a given JSON file"""

    def __init__(self):
        pass

    @staticmethod
    def read_json_file():
        """This method will read the JSON file and return Champion info"""
        try:
            with open('./champions.json', 'r', encoding= 'utf-8') as json_file: # the 'r' opens a file safely
                data = json.load(json_file) # the json.load function converts JSON data into a Python object (either dictionary or lists) -- Deserialization
                data = {int(champs["key"]): champs["name"] for champs in data["data"].values()}
                # data["data"].values() --> this is how we access the desired values
                # within the JSON dictionary that nested in another dictionary
            return data
        except FileNotFoundError:
            return "Error: File not found"
        except json.decoder.JSONDecodeError:
            return "Error: Invalid JSON file"
