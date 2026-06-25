from book import Book
from member import Member
from library import Library


def menu():
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. View All Books")
    print("4. Search Book")
    print("5. Add Member")
    print("6. View Members")
    print("7. Borrow Book")
    print("8. Return Book")
    print("9. Library Statistics")
    print("10. Save Data")
    print("11. Exit")


def main():
    library = Library()
    library.load_data()

    while True:
        menu()

        choice = input("\nEnter your choice: ")

        if choice == "1":
            isbn = input("Enter ISBN: ")
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            year = input("Enter Year: ")

            book = Book(isbn, title, author, year)
            library.add_book(book)

            print("Book added successfully!")

        elif choice == "2":
            isbn = input("Enter ISBN of book to remove: ")
            library.remove_book(isbn)

        elif choice == "3":
            library.display_books()

        elif choice == "4":
            keyword = input("Enter title, author, or ISBN: ")
            library.search_book(keyword)

        elif choice == "5":
            member_id = input("Enter Member ID: ")
            name = input("Enter Member Name: ")

            member = Member(member_id, name)
            library.add_member(member)

            print("Member added successfully!")

        elif choice == "6":
            library.display_members()

        elif choice == "7":
            member_id = input("Enter Member ID: ")
            isbn = input("Enter Book ISBN: ")

            library.borrow_book(member_id, isbn)

        elif choice == "8":
            member_id = input("Enter Member ID: ")
            isbn = input("Enter Book ISBN: ")

            library.return_book(member_id, isbn)

        elif choice == "9":
            library.show_statistics()

        elif choice == "10":
            library.save_data()
            print("Data saved successfully!")

        elif choice == "11":
            library.save_data()
            print("Thank you for using Library Management System.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
    