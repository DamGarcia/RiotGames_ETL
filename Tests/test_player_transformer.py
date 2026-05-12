"""This module contains unit tests for the PlayerTransformer class"""

__test__ = "test"

from unittest import TestCase
from Model.league_data import LeagueData
from Transform.player_transformer import PlayerTransformer

class TestPlayerTransformer(TestCase):
    """This class will test the functionality of the PlayerTransformer class"""
    def setUp(self):
        self.transformer = PlayerTransformer()

    def test_transform(self):
        """This test will check if the transform_input method correctly transforms the raw data into the expected format."""
        player_data = {
            "leagueId": "96494aac-f992-477f-91b5-c986c5c2f83f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f341",
            "puuid": "aIlpstp3f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f34FGBO4F7gOABBQUPx3f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f34v2A8IUS5RvNV2uDI4qBXJFoxqCoIGTqhRv7PGF9rjffLu9XPO9nSg",
            "queueType": "RANKED_SOLO_5x5",
            "tier": "GOLD",
            "rank": "I"
        }
        LeagueData(player_data)

        expected_output = {
            "leagueId": "96494aac-f992-477f-91b5-c986c5c2f83f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f341",
            "puuid": "aIlpstp3f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f34FGBO4F7gOABBQUPx3f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f34v2A8IUS5RvNV2uDI4qBXJFoxqCoIGTqhRv7PGF9rjffLu9XPO9nSg",
            "queueType": "RANKED_SOLO_5x5",
            "tier": "GOLD",
            "rank": "I"
        }
        transformed_data = self.transformer.transform_input(player_data)
        self.assertEqual(transformed_data, expected_output)

    def test_transform_with_missing_fields(self):
        """This test will check if the transform_input method correctly handles missing fields in the raw data."""
        player_data = {
            "leagueId": "7c2f8d1b-4a63f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f34-4e9f-b2c7-5d1a8f4e9c20",
            "puuid": "ZkR7mQv2HTdN5Ls8xYCCWJUa4p9B6IVO1TwMX3f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f34nEK7rCYKgpyrDpJLUsmiW8QHF2skggMv1YRP0oTh"
        }
        expected_output = {
            "leagueId": "7c2f8d1b-4a63f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f34-4e9f-b2c7-5d1a8f4e9c20",
            "puuid": "ZkR7mQv2HTdN5Ls8xYCCWJUa4p9B6IVO1TwMX3f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f34nEK7rCYKgpyrDpJLUsmiW8QHF2skggMv1YRP0oTh",
            "queueType": None,
            "tier": None,
            "rank": None
        }
        transformed_data = self.transformer.transform_input(player_data)
        self.assertEqual(transformed_data, expected_output)

    def test_transform_with_extra_fields(self):
        """This test will check if the transform_input method correctly ignores extra fields in the raw data."""
        player_data = {
            "leagueId": "3f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f34",
            "puuid": "QmT8xVn4JHcP2Ls9yZDDWRKb5u1F7IXO3f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f34AvNY4pFL8sDZLhqzsErKMVtnjX9RGJ3f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f34tlhhNw2ZSQ1pUi8",
            "queueType": "MleagueIdfielder",
            "rank": "II",
            "tier": "SILVER",
            "wins": 25
        }
        expected_output = {
            "leagueId": "3f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f34",
            "puuid": "QmT8xVn4JHcP2Ls9yZDDWRKb5u1F7IXO3f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f34AvNY4pFL8sDZLhqzsErKMVtnjX9RGJ3f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f34tlhhNw2ZSQ1pUi8",
            "queueType": "MleagueIdfielder",
            "rank": "II",
            "tier": "SILVER"
        }
        transformed_data = self.transformer.transform_input(player_data)
        self.assertEqual(transformed_data, expected_output)

    def test_transform_with_empty_data(self):
        """This test will check if the transform_input method correctly handles empty data."""
        player_data = {}
        expected_output = {
            "leagueId": None,
            "puuid": None,
            "queueType": None,
            "rank": None
        }
        transformed_data = self.transformer.transform_input(player_data)
        self.assertEqual(transformed_data, expected_output)

    def test_transform_with_null_values(self):
        """This test will check if the transform_input method correctly handles null values in the raw data."""
        player_data = {
            "leagueId": None,
            "puuid": None,
            "queueType": None,
            "rank": None
        }
        expected_output = {
            "leagueId": None,
            "puuid": None,
            "queueType": None,
            "rank": None
        }
        transformed_data = self.transformer.transform_input(player_data)
        self.assertEqual(transformed_data, expected_output)
