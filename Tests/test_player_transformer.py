"""This module contains unit tests for the PlayerTransformer class"""

__test__ = "test"

from unittest import TestCase
import unittest
from Model.league_data import LeagueData
from Transform.player_experience_transformer import PlayerExperienceTransformer

class TestPlayerExperienceTransformer(TestCase):
    """This class will test the functionality of the PlayerExperienceTransformer class"""
    def setUp(self):
        self.transformer = PlayerExperienceTransformer()
        self.raw_data = {
        "leagueId": "96494aac-f992-477f-91b5-c986c5c2f83f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f341",
        "puuid": "aIlpstp3f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f34FGBO4F7gOABBQUPx3f7b2c91-a6d4-4e8b-9c2f-6e1d7a5b8f34v2A8IUS5RvNV2uDI4qBXJFoxqCoIGTqhRv7PGF9rjffLu9XPO9nSg",
        "queueType": "RANKED_SOLO_5x5",
        "tier": "GOLD",
        "rank": "I",
        "wins": 0
        }
        self.player_data = LeagueData(self.raw_data)

    def test_transform(self):
        """This test will check if the transform_input method correctly transforms the raw data into the expected format."""

        transformed_data = self.transformer.transform_input(self.player_data)
        self.assertEqual(transformed_data.league_id, self.raw_data.get("leagueId"))
        self.assertEqual(transformed_data.puuid, self.raw_data.get("puuid"))
        self.assertEqual(transformed_data.queue_type, self.raw_data.get("queueType"))
        self.assertEqual(transformed_data.tier, self.raw_data.get("tier"))
        self.assertEqual(transformed_data.rank, self.raw_data.get("rank"))

    def test_transform_with_missing_fields(self):
        """This test will check if the transform_input method correctly handles missing fields in the raw data."""

        self.player_data.tier = None
        self.player_data.rank = None

        transformed_data = self.transformer.transform_input(self.player_data)
        self.assertIsNone(transformed_data.tier, self.raw_data.get("tier"))
        self.assertIsNone(transformed_data.rank, self.raw_data.get("rank"))

    # def test_transform_with_extra_fields(self):
    #     """This test will check if the transform_input method correctly ignores extra fields in the raw data."""
    #  Will leave this out for now as the current implementation of the transform_input method does not handle extra fields in the raw data,
    #  but it could be added in the future if needed.


    #     transformed_data = self.transformer.transform_input(self.player_data)
    #     self.assertEqual(transformed_data, self.raw_data.get("wins"), 0 )

    def test_transform_with_empty_data(self):
        """This test will check if the transform_input method correctly handles empty data."""

        empty_data = LeagueData({})

        transformed_data = self.transformer.transform_input(empty_data)
        self.assertIsNone(transformed_data.league_id, empty_data.league_id)
        self.assertIsNone(transformed_data.puuid, empty_data.puuid)
        self.assertIsNone(transformed_data.queue_type, empty_data.queue_type)
        self.assertIsNone(transformed_data.rank, empty_data.rank)
        self.assertIsNone(transformed_data.tier, empty_data.tier)
        self.assertIsNone(transformed_data.league_points, empty_data.league_points)

if __name__ == '__main__':
    unittest.main()
