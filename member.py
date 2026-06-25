class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, isbn):
        if isbn not in self.borrowed_books:
            self.borrowed_books.append(isbn)

    def return_book(self, isbn):
        if isbn in self.borrowed_books:
            self.borrowed_books.remove(isbn)

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "borrowed_books": self.borrowed_books
        }

    @classmethod
    def from_dict(cls, data):
        member = cls(
            data["member_id"],
            data["name"]
        )
        member.borrowed_books = data["borrowed_books"]
        return member

    def __str__(self):
        return f"ID: {self.member_id} | Name: {self.name} | Borrowed Books: {len(self.borrowed_books)}"
    