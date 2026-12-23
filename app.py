from library import Library
import logging

library = Library()


def main():
    while True:
        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book")
        print("2. Display Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Search Book")
        print("6. Exit")

        try:
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                book_id = input("Enter Book ID: ")
                title = input("Enter Book Title: ")
                author = input("Enter Author Name: ")

                print(library.add_book(book_id, title, author))

            elif choice == "2":
                print(library.display_books())

            elif choice == "3":
                book_id = input("Enter Book ID: ")
                print(library.issue_book(book_id))

            elif choice == "4":
                book_id = input("Enter Book ID: ")
                print(library.return_book(book_id))

            elif choice == "5":
                keyword = input("Enter Book Title: ")
                print(library.search_book(keyword))

            elif choice == "6":
                print("Thank you for using the library system.")
                break

            else:
                print("Invalid choice. Enter 1 to 6.")
                logging.warning("Invalid menu choice: %s", choice)

        except (ValueError, TypeError) as e:
            print("Invalid input. Please try again.")
            logging.error("Input error: %s", e)

        except (KeyboardInterrupt, EOFError):
            logging.info("Application closed by user.")
            print("\nApplication closed.")
            break


if __name__ == "__main__":
    main()