from abc import ABC, abstractmethod


class FineRepository(ABC):

    @abstractmethod
    def get_issue_record(self, issue_id):
        pass

    @abstractmethod
    def fine_exists(self, issue_id):
        pass

    @abstractmethod
    def create_fine(self, issue_id, member_id, amount):
        pass

    @abstractmethod
    def pay_fine(self, fine_id):
        pass

    @abstractmethod
    def get_fine_by_member(self, member_id):
        pass