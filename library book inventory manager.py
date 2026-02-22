import json
import os

FILE_NAME = "library_data.json"

class Book:
    def __init__(self, book_id, title, author, total_copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.issued_copies = 0

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "total_copies": self.total_copies,
            "issued_copies": self.issued_copies
        }

    def from_dict(data):
        book = Book(
            data["book_id"],
            data["title"],
            data["author"],
            data["total_copies"]
        )
        book.issued_copies = data["issued_copies"]
        return book

class Library:
    def __init__(self):
        self.books = {}  
        self.load_data()

    def add_book(self, book_id, title, author, total_copies):
        if book_id in self.books:
            print(" Book ID already exists!")
            return

        self.books[book_id] = Book(book_id, title, author, total_copies)
        self.save_data()
        print(" Book added successfully!")

    def search_book(self, keyword):
        found = False
        for book in self.books.values():
            if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower():
                self.display_book(book)
                found = True
        if not found:
            print(" No book found.")

    def issue_book(self, book_id):
        if book_id not in self.books:
            print(" Book not found.")
            return

        book = self.books[book_id]
        if book.issued_copies < book.total_copies:
            book.issued_copies += 1
            self.save_data()
            print(" Book issued successfully!")
        else:
            print(" No copies available.")

    def return_book(self, book_id):
        if book_id not in self.books:
            print(" Book not found.")
            return

        book = self.books[book_id]
        if book.issued_copies > 0:
            book.issued_copies -= 1
            self.save_data()
            print(" Book returned successfully!")
        else:
            print(" All copies are already in library.")

    def show_report(self):
        total_books = sum(book.total_copies for book in self.books.values())
        total_issued = sum(book.issued_copies for book in self.books.values())

        print("\n Library Report")
        print("Total Books:", total_books)
        print("Total Issued:", total_issued)
        print("Available:", total_books - total_issued)

    def display_book(self, book):
        print("\n----------------------")
        print("ID:", book.book_id)
        print("Title:", book.title)
        print("Author:", book.author)
        print("Total Copies:", book.total_copies)
        print("Issued Copies:", book.issued_copies)
        print("Available:", book.total_copies - book.issued_copies)
        print("----------------------")

    def save_data(self):
        with open(FILE_NAME, "w") as f:
            json.dump({bid: book.to_dict() for bid, book in self.books.items()}, f, indent=4)

    def load_data(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as f:
                data = json.load(f)
                for bid, book_data in data.items():
                    self.books[bid] = Book.from_dict(book_data)

def main():
    library = Library()

    while True:
        print("\n====== Library Menu ======")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Show Report")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            book_id = input("Enter Book ID: ")
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            copies = int(input("Enter Total Copies: "))
            library.add_book(book_id, title, author, copies)

        elif choice == "2":
            keyword = input("Enter title or author to search: ")
            library.search_book(keyword)

        elif choice == "3":
            book_id = input("Enter Book ID to issue: ")
            library.issue_book(book_id)

        elif choice == "4":
            book_id = input("Enter Book ID to return: ")
            library.return_book(book_id)

        elif choice == "5":
            library.show_report()

        elif choice == "6":
            print(" Exiting...")
            break

        else:
            print(" Invalid choice!")


if __name__ == "__main__":
    main()