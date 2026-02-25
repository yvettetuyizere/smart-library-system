from .core import Book, Library


# Duck Typing function
def borrow_item(item):
    return f"Borrowing item titled: {item.title}"


def main():
    lib = Library()

    b1 = Book("Python Basics", "TUYIZERE Yvette", 300)
    b2 = Book("Clean Code", "RURANGIRWA Anselme", 450)

    lib.add_book(b1, user_role="Admin")
    lib.add_book(b2, user_role="Admin")

    print("Books in library:")
    for book in lib:
        print(book)

    print(lib.borrow_book("Python Basics"))
    print(lib.return_book("Python Basics"))

    print(borrow_item(b1))


if __name__ == "__main__":
    main()