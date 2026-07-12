import hashlib

from dao.user_repository import UserRepository
from model.user import User
from util.db_connection import DBConnection
from util.logger_config import get_logger

logger = get_logger(__name__)


class UserRepositoryImpl(UserRepository):

    def __init__(self):
        self.connection = DBConnection.get_connection()

    def add_user(self, user):
        cursor = self.connection.cursor()
        try:
            query = "INSERT INTO Users(username, password, role) VALUES(%s, %s, %s)"
            hashed_password = hashlib.sha256( user.password.encode()).hexdigest()
            values = ( user.username, hashed_password, user.role)
            cursor.execute(query, values)
            self.connection.commit()
            user.user_id = cursor.lastrowid
            logger.info(f"User Added: {user.username}")
            return user
        except Exception as add_user_error:
            self.connection.rollback()
            logger.error(f"Add User Error: {add_user_error}")
            raise
        finally:
            cursor.close()

    def get_user_by_id(self, user_id):
        cursor = self.connection.cursor()
        try:
            query = "SELECT user_id, username, password, role FROM Users WHERE user_id = %s"
            cursor.execute(query, (user_id,))
            row = cursor.fetchone()
            if row:
                return User(
                    user_id=row[0],
                    username=row[1],
                    password=row[2],
                    role=row[3]
                )
            return None
        except Exception as user_fetch_error:
            logger.error(f"Get User By ID Error: {user_fetch_error}")
            raise
        finally:
            cursor.close()

    def get_user_by_username(self, username):
        cursor = self.connection.cursor()
        try:
            query = "SELECT user_id, username, password, role FROM Users WHERE username = %s"
            cursor.execute(query, (username,))
            row = cursor.fetchone()
            if row:
                return User(
                    user_id=row[0],
                    username=row[1],
                    password=row[2],
                    role=row[3]
                )
            return None
        except Exception as user_fetch_error:
            logger.error(f"Get User Error: {user_fetch_error}")
            raise
        finally:
            cursor.close()

    def get_all_users(self):
        cursor = self.connection.cursor()
        try:
            query = "SELECT user_id, username, password, role FROM Users"
            cursor.execute(query)
            rows = cursor.fetchall()
            users = []
            for row in rows:
                users.append(
                    User(
                        user_id=row[0],
                        username=row[1],
                        password=row[2],
                        role=row[3]
                    )
                )
            logger.info("All Users Retrieved Successfully")
            return users
        except Exception as users_fetch_error:
            logger.error(f"Get All Users Error: {users_fetch_error}")
            raise
        finally:
            cursor.close()

    def update_user(self, user):
        cursor = self.connection.cursor()
        try:
            query = "UPDATE Users SET username = %s, password = %s, role = %s WHERE user_id = %s"
            hashed_password = hashlib.sha256(user.password.encode()).hexdigest()
            values = (user.username,hashed_password,user.role,user.user_id)
            cursor.execute(query, values)
            self.connection.commit()
            logger.info(f"User Updated: {user.user_id}")
        except Exception as update_user_error:
            self.connection.rollback()
            logger.error(f"Update User Error: {update_user_error}")
            raise
        finally:
            cursor.close()

    def delete_user(self, user_id):
        cursor = self.connection.cursor()
        try:
            query = "DELETE FROM Users WHERE user_id = %s"
            cursor.execute(query, (user_id,))
            self.connection.commit()
            logger.info(f"User Deleted: {user_id}")
        except Exception as delete_user_error:
            self.connection.rollback()
            logger.error( f"Delete User Error: {delete_user_error}")
            raise
        finally:
            cursor.close()