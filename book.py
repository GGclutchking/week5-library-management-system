class Book:
    def __init__(self, isbn, title, author, year):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.year = year
        self.available = True

    def borrow_book(self):
        if self.available:
            self.available = False
            return True
        return False

    def return_book(self):
        self.available = True

    def to_dict(self):
        return {
            "isbn": self.isbn,
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "available": self.available
        }

    @classmethod
    def from_dict(cls, data):
        book = cls(
            data["isbn"],
            data["title"],
            data["author"],
            data["year"]
        )
        book.available = data["available"]
        return book

    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return f"ISBN: {self.isbn} | {self.title} by {self.author} ({self.year}) - {status}"
    