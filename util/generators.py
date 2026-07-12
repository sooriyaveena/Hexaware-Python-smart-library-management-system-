from util.logger_config import get_logger

logger = get_logger(__name__)


def overdue_books_generator(records):
    logger.info("Generating overdue book records")
    for record in records:
        if record.is_overdue():
            logger.info(f"Overdue Record Found: {record.issue_id}")
            yield record