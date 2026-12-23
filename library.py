import logging
from pathlib import Path

Path("logs").mkdir(exist_ok=True)

logging.basicConfig(
    filename="logs/library.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book_id, title, author):
        try:
            book_id = str(book_id).strip()
            title = title.strip()
            author = author.strip()

            if not book_id or not title or not author:
                raise ValueError("All fields are required.")

            if book_id in self.books:
                raise ValueError("Book ID already exists.")

            self.books[book_id] = {
                "title": title,
                "author": author,
                "available": True
            }

            logging.info("Book added: %s", title)
            return "Book added successfully."

        except ValueError as e:
            logging.error("Add book failed: %s", e)
            return str(e)

    def display_books(self):
        if not self.books:
            return "No books available."

        result = []

        for book_id, book in self.books.items():
            status = "Available" if book["available"] else "Issued"

            result.append(
                f"ID: {book_id} | "
                f"Title: {book['title']} | "
                f"Author: {book['author']} | "
                f"Status: {status}"
            )

        return "\n".join(result)

    def issue_book(self, book_id):
        try:
            book_id = str(book_id).strip()

            if book_id not in self.books:
                raise ValueError("Book not found.")

            if not self.books[book_id]["available"]:
                raise ValueError("Book is already issued.")

            self.books[book_id]["available"] = False

            logging.info("Book issued: %s", book_id)
            return "Book issued successfully."

        except ValueError as e:
            logging.error("Issue book failed: %s", e)
            return str(e)

    def return_book(self, book_id):
        try:
            book_id = str(book_id).strip()

            if book_id not in self.books:
                raise ValueError("Book not found.")

            if self.books[book_id]["available"]:
                raise ValueError("Book is already available.")

            self.books[book_id]["available"] = True

            logging.info("Book returned: %s", book_id)
            return "Book returned successfully."

        except ValueError as e:
            logging.error("Return book failed: %s", e)
            return str(e)

    def search_book(self, keyword):
        keyword = keyword.strip().lower()

        if not keyword:
            logging.warning("Empty search keyword.")
            return "Enter a valid search keyword."

        results = []

        for book_id, book in self.books.items():
            if keyword in book["title"].lower():
                results.append(
                    f"{book_id} - {book['title']} "
                    f"by {book['author']}"
                )

        if not results:
            logging.warning("Book not found: %s", keyword)
            return "No matching books found."

        return "\n".join(results)