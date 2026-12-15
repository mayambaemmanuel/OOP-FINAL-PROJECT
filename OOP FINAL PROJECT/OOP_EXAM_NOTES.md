# OOP Examination Notes
Quick revision for the Library Book Borrowing System. Line numbers match the current files. Open a source file in VS Code and use **Ctrl+G**, then enter the line number. Relative links work where the editor supports line fragments.
## Contents
- [OOP Concepts](#oop-concepts)
- [Automated Tests](#automated-tests)
- [System Features](#system-features)
- [Lecturer Questions](#lecturer-questions)
- [Presentation Checklist](#presentation-checklist)
## OOP Concepts
### Classes and Objects

**Definition:** A class is a blueprint; an object is an instance of that class.

**Location:** [main.py, lines 4–8](main.py#L4)

```python
class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
```

**Location:** [main.py, lines 153–155](main.py#L153)

```python
    library = Library()
    # Sample data makes the program easy to demonstrate immediately.
    library.books.append(Book('B1', 'Things Fall Apart', 'Chinua Achebe'))
```

**In this system:** Book defines the attributes of a book; main creates a Book object.

**Lecturer answer:** “Book is the blueprint and B1 is a book object.”

### Encapsulation

**Definition:** Encapsulation groups data with methods that work on it.

**Location:** [main.py, lines 9–16](main.py#L9)

```python
        # Encapsulation: the borrowing status is private to this class.
        self.__is_borrowed = False

    def is_available(self):
        return not self.__is_borrowed

    def set_borrowed(self, is_borrowed):
        self.__is_borrowed = is_borrowed
```

**In this system:** Book keeps its status in __is_borrowed and provides methods to check and update it. Double underscores use name mangling, not absolute privacy; the public setter relies on correct use.

**Lecturer answer:** “Book keeps borrowing status private and provides methods to access it.”

### Abstraction

**Definition:** Abstraction defines required behaviour without providing every detail.

**Location:** [main.py, lines 20–28](main.py#L20)

```python
class Member(ABC):
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    @abstractmethod
    def get_borrow_limit(self):
        pass
```

**In this system:** Member is abstract and requires each concrete member type to implement get_borrow_limit.

**Lecturer answer:** “Member defines a borrowing-limit method that each member type must provide.”

### Inheritance

**Definition:** Inheritance lets a child class reuse a parent class.

**Location:** [main.py, lines 32–34](main.py#L32)

```python
class StudentMember(Member):
    def __init__(self, member_id, name):
        super().__init__(member_id, name)
```

**Location:** [main.py, lines 40–42](main.py#L40)

```python
class StaffMember(Member):
    def __init__(self, member_id, name):
        super().__init__(member_id, name)
```

**In this system:** StudentMember and StaffMember inherit the shared attributes of Member.

**Lecturer answer:** “Students and staff inherit their common details from Member.”

### super()

**Definition:** super() gives a child class access to its parent implementation.

**Location:** [main.py, lines 32–34](main.py#L32)

```python
class StudentMember(Member):
    def __init__(self, member_id, name):
        super().__init__(member_id, name)
```

**Location:** [main.py, lines 40–42](main.py#L40)

```python
class StaffMember(Member):
    def __init__(self, member_id, name):
        super().__init__(member_id, name)
```

**In this system:** Both child constructors call Member.__init__ to initialize shared attributes.

**Lecturer answer:** “super initializes the member ID, name and borrowed-books list in the parent.”

### Polymorphism

**Definition:** Polymorphism lets the same call behave differently for different objects.

**Location:** [main.py, lines 36–37](main.py#L36)

```python
    def get_borrow_limit(self):
        return 2
```

**Location:** [main.py, lines 44–45](main.py#L44)

```python
    def get_borrow_limit(self):
        return 3
```

**Location:** [main.py, lines 120–122](main.py#L120)

```python
        # Polymorphism: the limit depends on the type of member.
        elif len(member.borrowed_books) >= member.get_borrow_limit():
            print('Error: This member has reached their borrowing limit.')
```

**In this system:** borrow_book calls get_borrow_limit on a member; Python chooses 2 or 3 based on the actual member object.

**Lecturer answer:** “The same method call returns the correct limit for a student or staff member.”

### Method Overriding

**Definition:** Overriding means a child class provides its own implementation of a parent method.

**Location:** [main.py, lines 26–28](main.py#L26)

```python
    @abstractmethod
    def get_borrow_limit(self):
        pass
```

**Location:** [main.py, lines 36–37](main.py#L36)

```python
    def get_borrow_limit(self):
        return 2
```

**Location:** [main.py, lines 44–45](main.py#L44)

```python
    def get_borrow_limit(self):
        return 3
```

**In this system:** Each subclass implements the abstract get_borrow_limit method with its own value.

**Lecturer answer:** “StudentMember and StaffMember override the method with limits of 2 and 3.”

### Method Overloading Approach

**Definition:** Default arguments allow one method to be called with different numbers of arguments.

**Location:** [main.py, lines 82–88](main.py#L82)

```python
    def search_books(self, title, author=None):
        if not title:
            print('Error: Enter a title to search for.')
            return
        found = False
        for book in self.books:
            if title.lower() in book.title.lower() and (not author or author.lower() in book.author.lower()):
```

**In this system:** search_books accepts a title alone or a title and author. This is a default argument, not traditional signature-based method overloading.

**Lecturer answer:** “I use an optional author argument to support two ways to search.”

### Aggregation

**Definition:** Aggregation is a relationship where an object holds references to other objects.

**Location:** [main.py, lines 21–24](main.py#L21)

```python
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []
```

**Location:** [main.py, lines 48–51](main.py#L48)

```python
class Library:
    def __init__(self):
        self.books = []
        self.members = []
```

**In this system:** Library stores references to books and members; objects can exist independently of the library. A member’s list also references books currently borrowed.

**Lecturer answer:** “Library holds references to books and members, and members track borrowed books.”

### Constructors

**Definition:** A constructor initializes an object when it is created.

**Location:** [main.py, lines 4–10](main.py#L4)

```python
class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        # Encapsulation: the borrowing status is private to this class.
        self.__is_borrowed = False
```

**Location:** [main.py, lines 32–34](main.py#L32)

```python
class StudentMember(Member):
    def __init__(self, member_id, name):
        super().__init__(member_id, name)
```

**In this system:** Book initializes details and availability; StudentMember calls the parent constructor.

**Lecturer answer:** “The constructors set each object’s starting information.”

### Object Lifecycle

**Definition:** An object is created, used and eventually discarded.

**Location:** [main.py, lines 4–10](main.py#L4)

```python
class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        # Encapsulation: the borrowing status is private to this class.
        self.__is_borrowed = False
```

**Location:** [main.py, lines 123–125](main.py#L123)

```python
        else:
            member.borrowed_books.append(book)
            book.set_borrowed(True)
```

**Location:** [main.py, lines 137–140](main.py#L137)

```python
        else:
            member.borrowed_books.remove(book)
            book.set_borrowed(False)
            print('Book returned successfully.')
```

**In this system:** A book starts available, becomes borrowed and becomes available on return. Its in-memory data is discarded when the program closes.

**Lecturer answer:** “The book changes status as it is borrowed and returned, and data resets when the program ends.”

### Error Handling

**Definition:** Error handling responds to invalid input and unexpected interruptions.

**Location:** [main.py, lines 109–119](main.py#L109)

```python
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
```

**Location:** [main.py, lines 206–210](main.py#L206)

```python
if __name__ == '__main__':
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print('\nInput interrupted. The library system has closed.')
```

**In this system:** Library validates IDs and availability; the entry point catches EOFError and KeyboardInterrupt.

**Lecturer answer:** “The program checks IDs and loan conditions and handles interrupted terminal input.”

## Automated Tests

Run `python -m unittest -v test_library` from the project folder. The command was executed successfully: **8 tests passed**. Run it again after changes.

| Test and location | What it tests | Expected outcome | Why it matters |
|---|---|---|---|
| [`test_add_and_duplicate_book`](test_library.py#L20), lines 20–23 | Adds a book and tries duplicate and empty IDs. | Valid add succeeds; invalid IDs are rejected. | Protects book records. |
| [`test_register_members_and_validation`](test_library.py#L25), lines 25–30 | Registers both types and tries duplicate, empty and invalid details. | Valid registrations succeed; invalid entries are rejected. | Checks member registration. |
| [`test_borrow_and_return`](test_library.py#L32), lines 32–41 | Borrows, attempts duplicate borrowing and wrong-member return, then returns. | Invalid actions are rejected and availability is restored. | Checks book and member interactions. |
| [`test_limits`](test_library.py#L43), lines 43–49 | Attempts a third student and fourth staff loan. | Both attempts are rejected. | Checks both borrowing limits. |
| [`test_invalid_ids`](test_library.py#L51), lines 51–54 | Uses missing book and member IDs for borrow and return. | An invalid-ID error appears. | Prevents operations on missing records. |
| [`test_search_and_view`](test_library.py#L56), lines 56–62 | Views books and searches title with and without author, including missing and empty searches. | Matches or appropriate messages appear. | Checks search and validation. |
| [`test_abstract_member_and_limits`](test_library.py#L64), lines 64–68 | Tries to create Member and checks both limits. | Member raises TypeError; limits are 2 and 3. | Checks abstraction and subclass behaviour. |
| [`test_menu_and_input_interruption`](test_library.py#L70), lines 70–76 | Runs menu, invalid choice, search, exit and end-of-file interruption. | The program continues, exits and reports interrupted input. | Checks the interface and EOF handling; it does not simulate Ctrl+C. |

## System Features

| Feature | Function | Location |
|---|---|---|
| Adding books | `Library.add_book()` | [main.py, lines 65–72](main.py#L65) |
| Viewing books | `Library.view_books()` | [main.py, lines 74–80](main.py#L74) |
| Searching books | `Library.search_books()` | [main.py, lines 82–93](main.py#L82) |
| Registering members | `Library.register_member()` | [main.py, lines 95–107](main.py#L95) |
| Borrowing books | `Library.borrow_book()` | [main.py, lines 109–126](main.py#L109) |
| Returning books | `Library.return_book()` | [main.py, lines 128–140](main.py#L128) |
| Viewing borrowed books | `Library.view_borrowed_books()` | [main.py, lines 142–149](main.py#L142) |
| Main menu | `main()` | [main.py, lines 152–203](main.py#L152) |

## Lecturer Questions

- **What is OOP?** A way to organize a program around objects that combine data and behaviour, such as `Book`.
- **Why use classes?** They group related details and operations, making books, members and library actions easier to understand.
- **What is an object?** An instance of a class; the sample `Book` with ID B1 is an object.
- **What is encapsulation?** Keeping data and related methods together; `Book` controls access to its name-mangled borrowing status through methods.
- **What is abstraction?** Defining required behaviour without all its details; `Member` requires subclasses to supply a borrowing limit.
- **What is inheritance?** Child classes reuse a parent class; student and staff members inherit shared details from `Member`.
- **What does `super()` do?** It calls the parent constructor to initialize common member details.
- **What is polymorphism?** The same `get_borrow_limit()` call returns the limit of the actual member type.
- **What is method overriding?** Each member subclass implements its own version of `get_borrow_limit()`.
- **How does the system use an overloading approach?** `search_books(title, author=None)` uses a default argument for a title-only or title-and-author search. It is not traditional signature-based overloading.
- **What is aggregation?** `Library` holds references to `Book` and `Member` objects that can exist independently.
- **What is a constructor?** An `__init__()` method initializes a new object, such as a book's ID, title, author and availability.
- **How was the system tested?** The eight built-in `unittest` cases check the main actions, validation, limits, object interactions and terminal input.

## Presentation Checklist

1. Introduce the system.
2. Explain the problem it solves for a school library.
3. Add a book with a new ID.
4. Register a member.
5. Borrow and return a book.
6. Demonstrate a borrowing restriction, such as trying to borrow an unavailable book.
7. Explain the important OOP concepts using the locations above.
8. Run `python -m unittest -v test_library` and show the results.
9. Conclude, noting that data is stored in memory and resets on exit.
