from service.fine_service import FineService
from exception.invalid_fine_exception import InvalidFineException
from util.decorators import admin_or_librarian_required
from util.logger_config import get_logger

logger = get_logger(__name__)


class FineController:

    def __init__(self):
        self.fine_service = FineService()

    @admin_or_librarian_required
    def calculate_fine(self, issue_id):
        try:
            fine_amount = self.fine_service.calculate_fine(
                issue_id)
            print(f"Fine Amount: Rs.{fine_amount:.2f}")
            return fine_amount
        except InvalidFineException as e:
            logger.warning(e.get_error_details())
            print(e)
            return None

    @admin_or_librarian_required
    def pay_fine(self, fine_id):
        try:
            self.fine_service.pay_fine(fine_id)
            print("Fine Paid Successfully")
        except Exception as e:
            logger.error(e)
            print(e)

    @admin_or_librarian_required
    def get_fine_by_member(self, member_id):
        try:
            return self.fine_service.get_fine_by_member(member_id)
        except InvalidFineException as e:
            logger.warning(e.get_error_details())
            print(e)
            return []