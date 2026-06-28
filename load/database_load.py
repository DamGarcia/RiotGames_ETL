"""This class will load the RiotGames data to the DB"""

from load.database_connection import DatabaseConnection
import logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

class DatabaseLoad:
    """This class will load the RiotGames data to the DB"""
    def __init__(self, connection: DatabaseConnection):
        self.connection = connection

    def load_league_players(self, player: dict) -> None:
        """This function will load the league player data to the DB"""
        with self.connection as conn: # return connection object first
            with conn.cursor() as cursor: # return cursor object
            # insert player data, retrieve generated player_id
            # had to rename 'rank' in DB to 'division' because rank is a reserved word in Postgres
                cursor.execute("""
                    INSERT INTO riotgames.data_product.league_player
                        (puuid, queue_type, tier, division, wins, losses, game_name, tag_line)
                    VALUES 
                        (%(puuid)s, %(queue_type)s, %(tier)s, %(division)s, %(wins)s, %(losses)s, %(game_name)s, %(tag_line)s) 
                    ON CONFLICT (puuid) DO UPDATE SET
                        tier = EXCLUDED.tier,
                        division = EXCLUDED.division,
                        wins = EXCLUDED.wins,
                        losses = EXCLUDED.losses,
                        game_name = EXCLUDED.game_name,
                        tag_line = EXCLUDED.tag_line
                    RETURNING player_id
                    """, player)
                result = cursor.fetchone()
                    # if puuid exists, the result will simply update
                    # EXCLUDED = the row that failed to insert and will instead be updated
                    # RETURNING player_id --- hands back the SERIAL value Postgres generated -
                    # - we need this to link champions to the correct player
                if not result:
                    raise ValueError("Failed to upset player with puuid %s", player["puuid"])

                player_id = result[0] # extract the int from the returned tuple

                for champ in player["champions"]:         # a simple for loop works best for injecting the player_id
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
                        """, player["champions"])
        logger.info("Data has been successfully loaded")