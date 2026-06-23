"""This class will load the RiotGames data to the DB"""

import psycopg2

class DBLoadController:
    """This class will load the RiotGames data to the DB"""
    def __init__(self, connection: psycopg2.extensions.connection):
        self.connection = connection

    def load_league_player(self, player: dict) -> None:
        """This function will load the league player data to the DB"""
        with self.connection.cursor() as cursor:

            # insert player data, retrieve generated player_id
            cursor.execute("""
            INSERT INTO riotgames.data_product.league_player
                (puuid, queue_type, tier, rank, game_name, tag_line)
            VALUES 
                (%(puuid)s, %(queue_type)s, %(tier)s, %(rank)s, %(game_name)s, %(tag_line)s) 
            ON CONFLICT (puuid) DO UPDATE SET
                tier = EXCLUDED.tier,
                rank = EXCLUDED.rank,
                game_name = EXCLUDED.game_name,
                tag_line = EXCLUDED.tag_line
            RETURNING player_id
            """, player)
        # if puuid exists, the result will simply update
        # EXCLUDED = the row that failed to insert and will instead be updated 
        # RETURNING player_id --- hands back the SERIAL value Postgres generated -
            # - we need this to link champions to the correct player
            result = cursor.fetchone()
            if result is None:
                raise ValueError(f"No player with puuid {player['puuid']}")
            player_id = result[0] # extract the int from the returned tuple

            # attach player_id to each champion, batch insert
            champions = [
                {**champ, "player_id": player_id}   # unpacks champion dict, injects player_id
                for champ in player["champions"]
            ]
            cursor.executemany("""
                INSERT INTO riotgames.data_product.player_champions
                    (player_id, champion_id, champion_name, champion_points, champion_level)
               VALUES
                    (%(player_id)s, %(champion_id)s, %(champion_name)s, %(champion_points)s, %(champion_level)s)
               ON CONFLICT (player_id, champion_id) DO UPDATE SET
                    champion_name = EXCLUDED.champion_name,
                    champion_points = EXCLUDED.champion_points,
                    champion_level = EXCLUDED.champion_level
           """, champions)
