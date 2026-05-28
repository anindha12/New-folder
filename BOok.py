class Book:
    def __init__(self, title):
        self.title = title
        self.is_borrowed = False

# Simple Library class
class Library:
    def __init__(self):
        self.books = []
        self.borrowed = []

    def add_book(self, book):
        self.books.append(book)

    def display_books(self):
        print("Books in library:")
        available_count = 0
        for book in self.books:
            status = "(Borrowed)" if book.title in self.borrowed else "(Available)"
            print(f"- {book.title} {status}")
            if status == "(Available)":
                available_count += 1
        print(f"\nNumber of available books: {available_count}\n")

    def borrow_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.title in self.borrowed:
                    print(f"'{book.title}' is already borrowed.")
                else:
                    self.borrowed.append(book.title)
                    book.is_borrowed = True
                    print(f"You borrowed '{book.title}'.")
                break
        else:
            print(f"'{title}' not found in library.")
        available_count = len([b for b in self.books if b.title not in self.borrowed])
        print(f"Number of available books: {available_count}\n")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.title in self.borrowed:
                    self.borrowed.remove(book.title)
                    book.is_borrowed = False
                    print(f"You returned '{book.title}'.")
                else:
                    print(f"You cannot return '{book.title}' because it was not borrowed.")
                break
        else:
            print(f"'{title}' not found in library.")


# Create library and add books
library = Library()
library.add_book(Book("The Hunger Games"))
library.add_book(Book("The Fault in Our Stars"))
library.add_book(Book("To Kill a Mockingbird"))
library.add_book(Book("Around the World in 80 Days"))

while True:
    library.display_books()
    action = input("Do you want to borrow or return a book? (borrow/return/exit): ").strip().lower()
    if action == "borrow":
        title = input("Enter the title to borrow: ").strip()
        if title:
            library.borrow_book(title)
    elif action == "return":
        title = input("Enter the title to return: ").strip()
        if title:
            library.return_book(title)
    elif action == "exit":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Please type 'borrow', 'return', or 'exit'.")
        