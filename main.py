"""
main.py
Console-based menu that drives the Library Management System.
Run with: python3 main.py
"""

from db import initialize_database
from models import Library


def print_menu():
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add a book")
    print("2. Remove a book")
    print("3. Search books")
    print("4. List all books")
    print("5. Add a member")
    print("6. List all members")
    print("7. Issue a book")
    print("8. Return a book")
    print("9. Show currently issued books")
    print("0. Exit")


def main():
    initialize_database()
    library = Library()

    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                title = input("Title: ").strip()
                author = input("Author: ").strip()
                isbn = input("ISBN: ").strip()
                copies = int(input("Number of copies: ").strip() or "1")
                book_id = library.add_book(title, author, isbn, copies)
                print(f"Book added successfully with ID {book_id}.")

            elif choice == "2":
                book_id = int(input("Book ID to remove: ").strip())
                if library.remove_book(book_id):
                    print("Book removed.")
                else:
                    print("No book found with that ID.")

            elif choice == "3":
                keyword = input("Search by title/author/ISBN: ").strip()
                results = library.search_books(keyword)
                if not results:
                    print("No matching books found.")
                for b in results:
                    print(b)

            elif choice == "4":
                books = library.list_books()
                if not books:
                    print("No books in the library yet.")
                for b in books:
                    print(b)

            elif choice == "5":
                name = input("Member name: ").strip()
                email = input("Member email: ").strip()
                member_id = library.add_member(name, email)
                print(f"Member added successfully with ID {member_id}.")

            elif choice == "6":
                members = library.list_members()
                if not members:
                    print("No members registered yet.")
                for m in members:
                    print(m)

            elif choice == "7":
                book_id = int(input("Book ID to issue: ").strip())
                member_id = int(input("Member ID: ").strip())
                txn_id = library.issue_book(book_id, member_id)
                print(f"Book issued. Transaction ID: {txn_id}")

            elif choice == "8":
                txn_id = int(input("Transaction ID to return: ").strip())
                library.return_book(txn_id)
                print("Book returned successfully.")

            elif choice == "9":
                rows = library.list_active_transactions()
                if not rows:
                    print("No books currently issued.")
                for txn_id, title, member_name, issue_date in rows:
                    print(f"Txn #{txn_id}: '{title}' -> {member_name} (issued {issue_date})")

            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Invalid choice, please try again.")

        except ValueError as ve:
            print(f"Error: {ve}")
        except Exception as e:
            print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
