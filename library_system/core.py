from .utils import track_access, permission_check


class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.borrowed = False

    # __str__
    def __str__(self):
        return f"{self.title} by {self.author}"

    # __len__
    def __len__(self):
        return self.pages

    # __eq__
    def __eq__(self, other):
        return (
            isinstance(other, Book)
            and self.title == other.title
            and self.author == other.author
        )


class Library:
    def __init__(self):
        self.books = []

    # Make iterable
    def __getitem__(self, index):
        return self.books[index]

    def __len__(self):
        return len(self.books)

    # Admin only
    @permission_check("Admin")
    def add_book(self, book, *, user_role=None):
        self.books.append(book)

    @track_access
    def borrow_book(self, title):
        for book in self.books:
            if book.title == title and not book.borrowed:
                book.borrowed = True
                return f"Borrowed: {book}"
        return "Not available"

    @track_access
    def return_book(self, title):
        for book in self.books:
            if book.title == title and book.borrowed:
                book.borrowed = False
                return f"Returned: {book}"
        return "Return failed"