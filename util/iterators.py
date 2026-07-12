from util.logger_config import get_logger

logger = get_logger(__name__)


class BookIterator:

    def __init__(self, books):

        self.books = books
        self.index = 0
        logger.info( f"BookIterator created with {len(books)} books")

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.books):
            logger.info("BookIterator reached end of collection")
            raise StopIteration
        book = self.books[self.index]
        self.index += 1
        return book