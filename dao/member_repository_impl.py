from dao.member_repository import MemberRepository
from model.member import Member
from util.db_connection import DBConnection
from util.logger_config import get_logger

logger = get_logger(__name__)

class MemberRepositoryImpl(MemberRepository):

    def __init__(self):
        self.connection = DBConnection.get_connection()

    def add_member(self, member):
        cursor = self.connection.cursor()
        try:
            query = "INSERT INTO Members(user_id, name, email, phone, address) VALUES(%s, %s, %s, %s, %s)"
            values = (
                member.user_id,
                member.name,
                member.email,
                member.phone,
                member.address)
            cursor.execute(query, values)
            self.connection.commit()
            logger.info(f"Member Added : {member.name}")
        except Exception as e:
            self.connection.rollback()
            logger.error(f"Add Member Error : {e}")
            raise
        finally:
            cursor.close()

    def get_member_by_id(self, member_id):
        cursor = self.connection.cursor()
        try:
            query = "SELECT member_id, user_id, name, email, phone, address FROM Members WHERE member_id=%s"
            cursor.execute(query, (member_id,))
            row = cursor.fetchone()
            if row:
                return Member(
                    member_id=row[0],
                    user_id=row[1],
                    name=row[2],
                    email=row[3],
                    phone=row[4],
                    address=row[5])
            return None
        except Exception as e:
            logger.error(f"Get Member Error : {e}")
            raise
        finally:
            cursor.close()

    def get_all_members(self):
        cursor = self.connection.cursor()
        try:
            query = "SELECT member_id, user_id,name, email, phone, address FROM Members"
            cursor.execute(query)
            rows = cursor.fetchall()
            members = []
            for row in rows:
                member = Member(
                    member_id=row[0],
                    user_id=row[1],
                    name=row[2],
                    email=row[3],
                    phone=row[4],
                    address=row[5])
                members.append(member)
            logger.info("All Members Retrieved Successfully")
            return members
        except Exception as e:
            logger.error(f"Get All Members Error : {e}")
            raise
        finally:
            cursor.close()

    def update_member(self, member):
        cursor = self.connection.cursor()
        try:
            query = "UPDATE Members SET name=%s, email=%s,phone=%s, address=%s WHERE member_id=%s"
            values = (
                member.name,
                member.email,
                member.phone,
                member.address,
                member.member_id
            )
            cursor.execute(query, values)
            self.connection.commit()
            logger.info(f"Member Updated : {member.member_id}")
        except Exception as error:
            self.connection.rollback()
            logger.error(f"Update Member Error : {error}")
            raise
        finally:
            cursor.close()

    def delete_member(self, member_id):
        cursor = self.connection.cursor()
        try:
            query = "DELETE FROM Members WHERE member_id=%s"
            cursor.execute(query, (member_id,))
            self.connection.commit()
            logger.info(f"Member Deleted : {member_id}")
        except Exception as e:
            self.connection.rollback()
            logger.error(f"Delete Member Error : {e}")
            raise
        finally:
            cursor.close()

    def get_member_by_user_id(self, user_id):
        cursor = self.connection.cursor()
        try:
            query = "SELECT member_id, user_id, name, email, phone, address FROM Members WHERE user_id = %s"
            cursor.execute(query, (user_id,))
            row = cursor.fetchone()
            if row:
                return Member(
                    member_id=row[0],
                    user_id=row[1],
                    name=row[2],
                    email=row[3],
                    phone=row[4],
                    address=row[5])
            return None
        except Exception as e:
            logger.error(f"Get Member By User ID Error : {e}")
            raise
        finally:
            cursor.close()