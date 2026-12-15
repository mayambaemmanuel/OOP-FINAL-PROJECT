import io
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from main import Book, Library, Member, StudentMember, StaffMember


class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.library = Library()
        self.library.books = [Book(str(i), 'Book ' + str(i), 'Author') for i in range(1, 7)]
        self.library.members = [StudentMember('S', 'Student'), StaffMember('T', 'Staff')]

    def output(self, method, *args):
        with redirect_stdout(io.StringIO()) as result:
            method(*args)
        return result.getvalue()

    def test_add_and_duplicate_book(self):
        self.assertIn('successfully', self.output(self.library.add_book, '7', 'New', 'Writer'))
        self.assertIn('already exists', self.output(self.library.add_book, '7', 'New', 'Writer'))
        self.assertIn('required', self.output(self.library.add_book, '', 'Title', 'Writer'))

    def test_register_members_and_validation(self):
        self.assertIn('Student member registered', self.output(self.library.register_member, 'S2', 'Ada', '1'))
        self.assertIn('Staff member registered', self.output(self.library.register_member, 'T2', 'Tom', '2'))
        self.assertIn('already exists', self.output(self.library.register_member, 'S2', 'Ada', '1'))
        self.assertIn('required', self.output(self.library.register_member, '', 'Ada', '1'))
        self.assertIn('Invalid member type', self.output(self.library.register_member, 'X', 'Ada', '3'))

    def test_borrow_and_return(self):
        self.assertIn('successfully', self.output(self.library.borrow_book, '1', 'S'))
        self.assertFalse(self.library.find_book('1').is_available())
        self.assertIn('already borrowed', self.output(self.library.borrow_book, '1', 'S'))
        self.assertIn('already borrowed', self.output(self.library.borrow_book, '1', 'T'))
        self.assertIn('Student', self.output(self.library.view_borrowed_books))
        self.assertIn('has not borrowed', self.output(self.library.return_book, '1', 'T'))
        self.assertIn('successfully', self.output(self.library.return_book, '1', 'S'))
        self.assertTrue(self.library.find_book('1').is_available())
        self.assertIn('No books', self.output(self.library.view_borrowed_books))

    def test_limits(self):
        for number in ('1', '2'):
            self.assertIn('successfully', self.output(self.library.borrow_book, number, 'S'))
        self.assertIn('limit', self.output(self.library.borrow_book, '3', 'S'))
        for number in ('3', '4', '5'):
            self.assertIn('successfully', self.output(self.library.borrow_book, number, 'T'))
        self.assertIn('limit', self.output(self.library.borrow_book, '6', 'T'))

    def test_invalid_ids(self):
        for action in (self.library.borrow_book, self.library.return_book):
            self.assertIn('Invalid book ID', self.output(action, 'missing', 'S'))
            self.assertIn('Invalid member ID', self.output(action, '1', 'missing'))

    def test_search_and_view(self):
        self.assertIn('Book 1', self.output(self.library.view_books))
        self.assertIn('Book 1', self.output(self.library.search_books, 'book 1'))
        self.assertIn('Book 1', self.output(self.library.search_books, 'book', 'AUTH'))
        self.assertIn('No books found', self.output(self.library.search_books, 'book', 'missing'))
        self.assertIn('No books found', self.output(self.library.search_books, 'missing'))
        self.assertIn('Enter a title', self.output(self.library.search_books, ''))

    def test_abstract_member_and_limits(self):
        with self.assertRaises(TypeError):
            Member('X', 'Name')
        self.assertEqual(self.library.members[0].get_borrow_limit(), 2)
        self.assertEqual(self.library.members[1].get_borrow_limit(), 3)

    def test_menu_and_input_interruption(self):
        result = subprocess.run([sys.executable, '-B', 'main.py'], input='9\n2\n3\nThings\nAchebe\n0\n', text=True, capture_output=True, check=True)
        self.assertIn('Invalid menu choice', result.stdout)
        self.assertIn('Things Fall Apart', result.stdout)
        self.assertIn('Thank you', result.stdout)
        result = subprocess.run([sys.executable, '-B', 'main.py'], input='1\n', text=True, capture_output=True, check=True)
        self.assertIn('Input interrupted', result.stdout)


if __name__ == '__main__':
    unittest.main()
