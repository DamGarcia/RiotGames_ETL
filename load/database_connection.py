"""This class will be utilized to create the PostgreSQL DB connection"""

import os
import psycopg2
from dotenv import load_dotenv


class DatabaseConnection:
    """This class will generate the DB connection"""
    def __init__(self):
        load_dotenv() ## enabling the use of .env credentials
        self.host = os.getenv("DB_HOST")
        self.port = os.getenv("DB_PORT")
        self.user = os.getenv("DB_USER")
        self.password = os.getenv("DB_PASSWORD")
        self.database = os.getenv("DB_NAME")
        self.conn = None # the creation will only be made once the User actually runs a query

    def __enter__(self): ## specific to Python and making connections
        """This function will create a database connection to the Postgres database."""

        self.conn = psycopg2.connect(       # creates the initial connection to the Postgres DB / returns a connection object
            host = self.host,
            port = self.port,
            dbname = self.database,
            user = self.user,
            password = self.password
        )
        return self.conn # this statement bounds the returned value to the variable conn in a 'with' statement
        # - returns a raw psycopg2 connection object
        # with DatabaseConnection() as conn is a "wrapper instance"
        # allows the __enter__ function to run, create the connection and returns that - not the credentials

        # cursor = conn.cursor()      # creates the cursor object that executes the SQL queries and retrieve results
        # cursor.excecute("SELECT 1: ") # '.execute' only sends the query
        # result = cursor.fetchone() # '.fetchone' retrieves the query result
        # print(result)
        # cursor.close() # closes the connection -- important to avoid using resources
        # conn.close() # closes the connection
            # cursor.close()
            # conn.close()

    def __exit__ (self, exc_type, exc_value, exc_traceback): # exc_value holds the actual exception instance
        # exc_traceback holds the traceback object - the call-stack path the code took to reach the exception
        # replace a manual try/except block
        """This function is automatically called when a 'with' block ends.
        The parameters are ALWAYS passed --- their values depend on what happens within the block"""

        if exc_type: # this variable holds the exception's class
            self.conn.rollback() # does not handle an exception - strictly deals
            # with undoing any uncommitted changes made to the DB
        else:
            self.conn.commit()
        self.conn.close()
    # This class does NOT explicitly have a 'Return' statement -- exceptions will need to be handled
    # by the User making the connection
