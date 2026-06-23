"""This class will hold the SQL queries that will call in data from our DB"""

import psycopg2

class DBQueryController:
    """This will hold the SQL queries that will call in data from our DB"""

    def __init__(self, connection: psycopg2.extensions.connection): # connection type hint
        self.connection = connection

    def query_league_player(self) -> list[tuple]:
        """This function will query the league players table"""
        with self.connection.cursor() as cursor:
            cursor.execute("SELECT * FROM riotgames.data_product.league_player")
            return cursor.fetchall()
