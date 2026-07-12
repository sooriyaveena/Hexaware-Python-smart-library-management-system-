from util.logger_config import get_logger
import mysql.connector

logger = get_logger(__name__)

class DBConnection:

    connection = None

    @staticmethod
    def get_connection():

        if (DBConnection.connection is not None and DBConnection.connection.is_connected()):
            return DBConnection.connection

        try:
            DBConnection.connection = mysql.connector.connect(
                host="localhost",
                user="root",
                password="root",
                database="smart_library_db"
            )

        except Exception as database_connection:
            logger.error(f"Database Connection Error: {database_connection}")
            print("Database Connection Failed")

        else:
            logger.info("Database Connected Successfully")
           # print("Database Connected Successfully")

        finally:
            pass

        return DBConnection.connection

    @staticmethod
    def close_connection():

        if (DBConnection.connection is not None and DBConnection.connection.is_connected()):
            DBConnection.connection.close()
            logger.info("Database Connection Closed")
            print("Database Connection Closed")