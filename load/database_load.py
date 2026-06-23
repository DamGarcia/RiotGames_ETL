"""This class will load the RiotGames data to the DB"""

from load.database_connection import DatabaseConnection

class DatabaseLoad:
    """This class will load the RiotGames data to the DB"""
    def __init__(self, connection: DatabaseConnection):
        self.connection = connection

    def load_league_player(self, player: dict) -> None:
        """This function will load the league player data to the DB"""
        with self.connection as cursor:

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
            # champions = [                           # creates a large performance cost with processing large datasets
            #     {**champ, "player_id": player_id}   # unpacks champion dict, injects player_id
            #     for champ in player["champions"]    # this unpacking creates a lot of short-lived object memory
            # ]                                       # because it creates copies of the data

            champions = player['champions'] # because the player object has a structured champion dict
            for champ in champions:         # a simple for loop works best for injecting the player_id
                champ['player_id'] = player_id # operates in 0(1) space complexity -- no memory allocation overhead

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
