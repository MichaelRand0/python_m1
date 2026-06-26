from dataclasses import dataclass
import uuid

@dataclass
class Book:
    name: str
    author: str
    year: int
    available: bool
    
    @property
    def info(self) -> str:
        return f"{self.name} by {self.author} ({self.year}): {"Available" if self.available else "Not available"}"
    
book1 = Book("Crime and Punishment", "Fedor Dostoevsky", 1866, True)

class NotAvailableError(Exception):
    pass

class BorrowLimitError(Exception):
    pass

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