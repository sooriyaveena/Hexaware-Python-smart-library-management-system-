from abc import ABC, abstractmethod

class MemberRepository(ABC):

    @abstractmethod
    def add_member(self, member):
        pass

    @abstractmethod
    def update_member(self, member):
        pass

    @abstractmethod
    def delete_member(self, member_id):
        pass

    @abstractmethod
    def get_member_by_id(self, member_id):
        pass

    @abstractmethod
    def get_all_members(self):
        pass

    @abstractmethod
    def get_member_by_user_id(self, user_id):
        pass