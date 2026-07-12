from dao.fine_repository_impl import FineRepositoryImpl
from exception.invalid_fine_exception import InvalidFineException
from model.fine import Fine
from util.logger_config import get_logger

logger = get_logger(__name__)


class FineService:

    def __init__(self):
        self.fine_repo = FineRepositoryImpl()

    def calculate_fine(self, issue_id):
        issue = self.fine_repo.get_issue_record(issue_id)
        if issue is None:
            raise InvalidFineException(f"Issue ID {issue_id} not found.")
        due_date, return_date, member_id = issue
        if return_date is None:
            raise InvalidFineException("Book has not been returned yet.")
        if self.fine_repo.fine_exists(issue_id):
            raise InvalidFineException("Fine has already been generated.")
        days_late = (return_date - due_date).days
        if days_late <= 0:
            return 0
        fine_amount = (days_late *Fine.FINE_RATE_PER_DAY)
        self.fine_repo.create_fine(issue_id, member_id, fine_amount)
        logger.info(f"Fine calculated for Issue ID {issue_id}")
        return fine_amount

    def pay_fine(self, fine_id):
        self.fine_repo.pay_fine(fine_id)
        logger.info(f"Fine Paid {fine_id}")

    def get_fine_by_member(self, member_id):
        fines = self.fine_repo.get_fine_by_member(member_id)
        if not fines:
            raise InvalidFineException(f"No fine found for Member ID {member_id}")
        return fines