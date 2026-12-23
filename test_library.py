import unittest
from library import Library


class TestLibrary(unittest.TestCase):

    def setUp(self):
        self.library = Library()

    def test_add_book(self):
        result = self.library.add_book(
            "101", "Python", "John"
        )
        self.assertEqual(
            result, "Book added successfully."
        )

    def test_empty_fields(self):
        result = self.library.add_book("", "", "")
        self.assertEqual(
            result, "All fields are required."
        )

    def test_duplicate_book(self):
        self.library.add_book("101", "Python", "John")

        result = self.library.add_book(
            "101", "Java", "David"
        )

        self.assertEqual(
            result, "Book ID already exists."
        )

    def test_issue_book(self):
        self.library.add_book("101", "Python", "John")

        result = self.library.issue_book("101")

        self.assertEqual(
            result, "Book issued successfully."
        )

    def test_return_book(self):
        self.library.add_book("101", "Python", "John")
        self.library.issue_book("101")

        result = self.library.return_book("101")

        self.assertEqual(
            result, "Book returned successfully."
        )

    def test_book_not_found(self):
        result = self.library.issue_book("999")
        self.assertEqual(result, "Book not found.")

    def test_search_book(self):
        self.library.add_book("101", "Python", "John")
        result = self.library.search_book("Python")
        self.assertIn("Python", result)


if __name__ == "__main__":
    unittest.main()