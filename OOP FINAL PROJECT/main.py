from abc import ABC, abstractmethod


class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        # Encapsulation: the borrowing status is private to this class.
        self.__is_borrowed = False

    def is_available(self):
        return not self.__is_borrowed

    def set_borrowed(self, is_borrowed):
        self.__is_borrowed = is_borrowed


# Abstraction: every type of member must provide a borrowing limit.
class Member(ABC):
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    @abstractmethod
    def get_borrow_limit(self):
        pass


# Inheritance: students and staff share the details in Member.
class StudentMember(Member):
    def __init__(self, member_id, name):
        super().__init__(member_id, name)

    def get_borrow_limit(self):
        return 2


class StaffMember(Member):
    def __init__(self, member_id, name):
        super().__init__(member_id, name)

    def get_borrow_limit(self):
        return 3


class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def find_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    def find_member(self, member_id):
        for member in self.members:
            if member.member_id == member_id:
                return member
        return None

    def add_book(self, book_id, title, author):
        if not book_id or not title or not author:
            print('Error: Book ID, title, and author are required.')
        elif self.find_book(book_id):
            print('Error: That book ID already exists.')
        else:
            self.books.append(Book(book_id, title, author))
            print('Book added successfully.')

    def view_books(self):
        if not self.books:
            print('There are no books in the library.')
            return
        for book in self.books:
            status = 'Available' if book.is_available() else 'Borrowed'
            print(f'ID: {book.book_id} | Title: {book.title} | Author: {book.author} | {status}')

    def search_books(self, title, author=None):
        if not title:
            print('Error: Enter a title to search for.')
            return
        found = False
        for book in self.books:
            if title.lower() in book.title.lower() and (not author or author.lower() in book.author.lower()):
                status = 'Available' if book.is_available() else 'Borrowed'
                print(f'ID: {book.book_id} | Title: {book.title} | Author: {book.author} | {status}')
                found = True
        if not found:
            print('No books found with that title.')

    def register_member(self, member_id, name, member_type):
        if not member_id or not name:
            print('Error: Member ID and name are required.')
        elif self.find_member(member_id):
            print('Error: That member ID already exists.')
        elif member_type == '1':
            self.members.append(StudentMember(member_id, name))
            print('Student member registered successfully.')
        elif member_type == '2':
            self.members.append(StaffMember(member_id, name))
            print('Staff member registered successfully.')
        else:
            print('Error: Invalid member type. Choose 1 or 2.')

    def borrow_book(self, book_id, member_id):
        book = self.find_book(book_id)
        member = self.find_member(member_id)
        if book is None:
            print('Error: Invalid book ID.')
        elif member is None:
            print('Error: Invalid member ID.')
        elif book in member.borrowed_books:
            print('Error: This member has already borrowed that book.')
        elif not book.is_available():
            print('Error: This book is already borrowed.')
        # Polymorphism: the limit depends on the type of member.
        elif len(member.borrowed_books) >= member.get_borrow_limit():
            print('Error: This member has reached their borrowing limit.')
        else:
            member.borrowed_books.append(book)
            book.set_borrowed(True)
            print('Book borrowed successfully.')

    def return_book(self, book_id, member_id):
        book = self.find_book(book_id)
        member = self.find_member(member_id)
        if book is None:
            print('Error: Invalid book ID.')
        elif member is None:
            print('Error: Invalid member ID.')
        elif book not in member.borrowed_books:
            print('Error: This member has not borrowed that book.')
        else:
            member.borrowed_books.remove(book)
            book.set_borrowed(False)
            print('Book returned successfully.')

    def view_borrowed_books(self):
        found = False
        for member in self.members:
            for book in member.borrowed_books:
                print(f'Book: {book.title} (ID: {book.book_id}) | Member: {member.name} (ID: {member.member_id})')
                found = True
        if not found:
            print('No books are currently borrowed.')


def main():
    library = Library()
    # Sample data makes the program easy to demonstrate immediately.
    library.books.append(Book('B1', 'Things Fall Apart', 'Chinua Achebe'))
    library.books.append(Book('B2', 'The River and the Source', 'Margaret Ogola'))
    library.books.append(Book('B3', 'A Grain of Wheat', 'Ngugi wa Thiong\'o'))
    library.members.append(StudentMember('M1', 'Alice'))
    library.members.append(StaffMember('M2', 'James'))

    while True:
        print('\nLIBRARY BOOK BORROWING SYSTEM')
        print('1. Add Book')
        print('2. View All Books')
        print('3. Search Book')
        print('4. Register Member')
        print('5. Borrow Book')
        print('6. Return Book')
        print('7. View Borrowed Books')
        print('0. Exit')
        choice = input('Enter your choice: ').strip()

        if choice == '1':
            book_id = input('Book ID: ').strip()
            title = input('Title: ').strip()
            author = input('Author: ').strip()
            library.add_book(book_id, title, author)
        elif choice == '2':
            library.view_books()
        elif choice == '3':
            title = input('Enter a title to search: ').strip()
            author = input('Author (optional; press Enter to skip): ').strip()
            library.search_books(title, author or None)
        elif choice == '4':
            member_id = input('Member ID: ').strip()
            name = input('Name: ').strip()
            member_type = input('Member type (1. Student, 2. Staff): ').strip()
            library.register_member(member_id, name, member_type)
        elif choice == '5':
            book_id = input('Book ID: ').strip()
            member_id = input('Member ID: ').strip()
            library.borrow_book(book_id, member_id)
        elif choice == '6':
            book_id = input('Book ID: ').strip()
            member_id = input('Member ID: ').strip()
            library.return_book(book_id, member_id)
        elif choice == '7':
            library.view_borrowed_books()
        elif choice == '0':
            print('Thank you for using the library system.')
            break
        else:
            print('Error: Invalid menu choice. Please try again.')


if __name__ == '__main__':
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print('\nInput interrupted. The library system has closed.')
