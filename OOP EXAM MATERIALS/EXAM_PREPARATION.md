# Examination preparation

## The problem

A school library needs to know which books are available and who borrowed each one. Paper records can be slow to search and update. This program gives a librarian a simple menu to manage books and members in memory.

## Classes, attributes and methods

- **Book:** `book_id`, `title` and `author` identify a copy. `__is_borrowed` stores its private status. `__init__()` starts it available, `is_available()` checks it, and `set_borrowed()` changes it.
- **Member:** an abstract parent. `member_id` and `name` identify a person; `borrowed_books` holds references to their books. Its constructor sets these fields. Abstract `get_borrow_limit()` requires each member type to give a limit.
- **StudentMember and StaffMember:** inherit Member. Their constructors use `super().__init__(member_id, name)` to run the parent's setup. Their `get_borrow_limit()` methods return 2 and 3 respectively.
- **Library:** `books` and `members` are lists of objects. `find_book()` and `find_member()` look up IDs. `add_book()` and `register_member()` validate and add records. `view_books()` displays availability; `search_books()` searches by title and optionally author. `borrow_book()` checks IDs, availability and the limit before updating both records. `return_book()` verifies the member has the book before updating both. `view_borrowed_books()` displays current loans.
- **main():** creates the library and samples, displays the menu and passes user input to Library methods. The final `try`/`except` handles Ctrl+C and end-of-file.

## Concepts and relationships

A **class** is a design; an **object** is an individual created from that design, such as `Book('B1', 'Things Fall Apart', 'Chinua Achebe')`. A constructor (`__init__`) sets starting values. A new Book starts available; borrowing changes its status, returning restores availability, and closing the application discards the in-memory records.

**Encapsulation:** `Book.__is_borrowed` is name-mangled by Python. `is_available()` reads it and `set_borrowed()` updates it. The Library uses the setter only after checking the loan. Python privacy is not absolute, and the public setter can be misused outside the normal Library flow.

**Abstraction:** `Member(ABC)` and `@abstractmethod` on `get_borrow_limit()` require a concrete subclass to provide a limit. This gives all member types a common rule without inventing a generic limit.

**Inheritance:** `StudentMember(Member)` and `StaffMember(Member)` reuse the parent's attributes. `super()` calls the parent constructor, avoiding repeated setup.

**Overriding and polymorphism:** both subclasses define `get_borrow_limit()`. In `Library.borrow_book()`, the same call `member.get_borrow_limit()` returns 2 for a student or 3 for staff. Python selects the method for the actual object at runtime (dynamic binding).

**Flexible arguments:** `search_books(title, author=None)` can be called with a title or with both title and author. Python does not select between methods by signature as traditional overloading does; a default argument is a simple alternative.

**Aggregation and association:** Library holds references to Book and Member objects in lists. The objects can exist independently of the Library. A member's `borrowed_books` list references Book objects while borrowed. The Library checks and updates both the book and member when borrowing or returning. See `UML.svg`: hollow diamonds are at the Library end; a hollow triangle points to the parent Member.

## Practice questions

1. **Why use a Book class?** It keeps a book's information and availability methods together.
2. **What is an object?** A particular instance of a class, such as the book with ID B1.
3. **What does `self` mean?** It refers to the current object in an instance method.
4. **What does `__init__` do?** It initializes an object when created.
5. **Why is the status private?** To encourage controlled access through Book methods.
6. **Is Python privacy absolute?** No. Double underscores use name mangling, and the public setter can still be called.
7. **Why is Member abstract?** A generic Member has no defined limit; each concrete type must provide one.
8. **Can you create Member directly?** No, because its abstract method is not implemented there.
9. **What is inheritance here?** StudentMember and StaffMember inherit shared member details from Member.
10. **Why call super()?** It runs the parent constructor to initialize shared data.
11. **What is overriding?** Each subclass supplies its own version of `get_borrow_limit()`.
12. **Where is polymorphism?** `borrow_book()` calls that same method on either member type and gets its respective limit.
13. **What is dynamic binding?** Python chooses the actual object's method when the call runs.
14. **How does optional author search work?** `author=None` is the default; a supplied author must also match.
15. **Does this use traditional signature overloading?** No. Python uses one method with an optional argument.
16. **What is aggregation here?** Library holds references to Book and Member objects that can exist independently.
17. **How is double borrowing prevented?** `borrow_book()` checks `is_available()` before adding the book.
18. **How is a wrong return prevented?** `return_book()` checks the book is in that member's list.
19. **What happens on exit?** In-memory data is lost and samples are recreated next time.
20. **Why test both limits?** They differ, so checking just one type would not prove the other works.

## Five practice changes

Make these changes in a practice copy, run `python -m unittest -v test_library`, and adjust expected tests if the rule intentionally changes.

1. **Change the student limit to 4:** change `return 2` to `return 4` in `StudentMember.get_borrow_limit()`. Explain that the test expecting 2 must also change.
2. **Change the staff limit to 5:** change `return 3` to `return 5` in `StaffMember.get_borrow_limit()`. Update the staff-limit test to borrow five books before checking the sixth.
3. **Add a sample book:** in `main()`, add `library.books.append(Book('B4', 'Python Basics', 'A. Author'))`. Choose a unique ID.
4. **Change a sample member name:** change `StudentMember('M1', 'Alice')` in `main()` to `StudentMember('M1', 'Mary')`.
5. **Change the empty-loan message:** replace `print('No books are currently borrowed.')` in `view_borrowed_books()` with `print('There are no current loans.')`. Update the test that checks the old message.

## Demonstration plan

1. Run `python main.py`, view all books, and explain B1–B3 are sample copies.
2. Search for `Things` and enter `Achebe` as the optional author; repeat without an author.
3. Add book B4 and register a new student and staff member with unique IDs.
4. Borrow B1 for M1, view loans and show B1 as borrowed. Try borrowing B1 for M2 to show rejection.
5. Borrow B2 for M1, then try B3 for M1 to show the student limit. Return B1 and show it is available again.
6. Explain the five classes and point to the constructor, private status, abstract method, `super()`, overridden limits and list relationships in `main.py` and `UML.svg`.
7. Run `python -m unittest -v test_library`. Explain what the tests check and that data resets after exit.

## Academic integrity

Study and practice the code until you can explain and modify it yourself. Acknowledge significant AI assistance as your lecturer or institution requires; do not present work you cannot defend as independently written.
