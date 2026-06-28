"""This class will handle reading JSON file data from the RiotGames API Data Dragon file"""

import os
import json
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(str(__file__)))) # this sets the base directory
# to main project where the JSON is found -- type hinting as str to be explicit what data type __file__ is

class JSONDataController:
    """This class will allow the program to read from a given JSON file"""

    def __init__(self):
        pass

    @staticmethod
    def read_json_file() -> dict[int, str] | None:
        """This method will read the JSON file and builds key:name lookup dictionary"""
        file_path = os.path.join(BASE_DIR, "champions.json") # safer to set file as a variable for reusability

        try:
            with open(file_path, 'r', encoding= 'utf-8') as json_file: # the 'r' opens a file safely
                raw_data = json.load(json_file) # the json.load function converts JSON data into a Python object (either dictionary or lists) -- Deserialization

                processed_data = {
                    int(champs["key"]): champs["name"]
                    for champs in raw_data["data"].values()
                    # data["data"].values() --> this is how we access the nested dictionary values in the JSON
                }

                return processed_data # the result gives access to the desired champion data dictionary directly
        except FileNotFoundError as f:
            logger.error("There was an error locating the JSON file at %s: %s", file_path, f)
        except json.decoder.JSONDecodeError as j:
            logger.error("There was an error parsing the JSON file: %s", j)
        except (KeyError, TypeError) as e:
            logger.error("The JSON schema has unexpected attributes or missing keys: %s", e, exc_info=True)

        return None
