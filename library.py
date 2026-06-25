import json
from book import Book
from member import Member


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    # -------------------------
    # Book Management
    # -------------------------
    def add_book(self, book):
        self.books[book.isbn] = book

    def remove_book(self, isbn):
        if isbn in self.books:
            del self.books[isbn]
            print("Book removed successfully.")
        else:
            print("Book not found.")

    def display_books(self):
        if not self.books:
            print("No books available.")
            return

        for book in self.books.values():
            print(book)

    def search_book(self, keyword):
        found = False

        for book in self.books.values():
            if (
                keyword.lower() in book.title.lower()
                or keyword.lower() in book.author.lower()
                or keyword == book.isbn
            ):
                print(book)
                found = True

        if not found:
            print("No matching books found.")

    # -------------------------
    # Member Management
    # -------------------------
    def add_member(self, member):
        self.members[member.member_id] = member

    def display_members(self):
        if not self.members:
            print("No members registered.")
            return

        for member in self.members.values():
            print(member)

    # -------------------------
    # Borrow / Return
    # -------------------------
    def borrow_book(self, member_id, isbn):
        if member_id not in self.members:
            print("Member not found.")
            return

        if isbn not in self.books:
            print("Book not found.")
            return

        book = self.books[isbn]
        member = self.members[member_id]

        if book.borrow_book():
            member.borrow_book(isbn)
            print("Book borrowed successfully.")
        else:
            print("Book is already borrowed.")

    def return_book(self, member_id, isbn):
        if member_id not in self.members:
            print("Member not found.")
            return

        if isbn not in self.books:
            print("Book not found.")
            return

        book = self.books[isbn]
        member = self.members[member_id]

        book.return_book()
        member.return_book(isbn)

        print("Book returned successfully.")

    # -------------------------
    # Statistics
    # -------------------------
    def show_statistics(self):
        total_books = len(self.books)
        available_books = sum(
            1 for book in self.books.values() if book.available
        )
        borrowed_books = total_books - available_books

        print("\nLibrary Statistics")
        print("------------------")
        print(f"Total Books: {total_books}")
        print(f"Available Books: {available_books}")
        print(f"Borrowed Books: {borrowed_books}")
        print(f"Total Members: {len(self.members)}")

    # -------------------------
    # Save Data
    # -------------------------
    def save_data(self):
        books_data = [
            book.to_dict() for book in self.books.values()
        ]

        members_data = [
            member.to_dict() for member in self.members.values()
        ]

        with open("data/books.json", "w") as file:
            json.dump(books_data, file, indent=4)

        with open("data/members.json", "w") as file:
            json.dump(members_data, file, indent=4)

    # -------------------------
    # Load Data
    # -------------------------
    def load_data(self):
        try:
            with open("data/books.json", "r") as file:
                books_data = json.load(file)

                for book_data in books_data:
                    book = Book.from_dict(book_data)
                    self.books[book.isbn] = book
        except FileNotFoundError:
            pass

        try:
            with open("data/members.json", "r") as file:
                members_data = json.load(file)

                for member_data in members_data:
                    member = Member.from_dict(member_data)
                    self.members[member.member_id] = member
        except FileNotFoundError:
            pass
        