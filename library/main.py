from models import Book, Member
    
book1 = Book("Crime and Punishment", "Fedor Dostoevsky", 1866, True)
alice = Member(name="Alice")

alice.borrow_book(book1)

for book in alice.borrowed_books:
    print(f"Book: {book}")