import uuid
from .book import Book
from exceptions import BorrowLimitError, NotAvailableError

class Member:
    books_limit = 3
    def __init__(self, name: str):
        self.id: uuid.UUID = uuid.uuid4()
        self.borrowed_books = []
        self.name = name

    def __str__(self):
        return f"Member: {self.name} ({len(self.borrowed_books)} books borrowed)"

    def borrow_book(self, book: Book):
        if book.available:
            if len(self.borrowed_books) < self.books_limit:
                self.borrowed_books.append(book)
                book.available = False
            else:
                raise BorrowLimitError
        else:
            raise NotAvailableError
    def return_book(self, book: Book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            book.available = True
    @property
    def active_books(self) -> int:
        return len(self.borrowed_books)

class PremiumMember(Member):
    books_limit = 10