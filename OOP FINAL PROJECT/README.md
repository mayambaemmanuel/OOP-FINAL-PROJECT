# Library Book Borrowing System

A command-line Python application for a small school library. It records books, members and current loans in memory, helping a librarian replace manual tracking and enforce borrowing limits.

## Features and objectives

Add and find books, register students and staff, borrow and return books, and view current loans. Students can borrow 2 books and staff can borrow 3. Book and member IDs must be unique and are case-sensitive. Search matches part of a title, optionally narrowed by author. The program starts with books B1–B3, student M1 (Alice) and staff member M2 (James).

## Run and test

Requires Python 3, with no third-party packages. Open a terminal in this folder:

```text
python main.py
python -m unittest -v test_library
```

Use `py` or `python3` if your system uses that command. Choose 0 to exit. Input interruption (Ctrl+C or end-of-file) closes the program cleanly.

## OOP in the code

- **Classes and objects:** `main.py` defines `Book`, `Member`, `StudentMember`, `StaffMember` and `Library`; `main()` creates sample objects.
- **Encapsulation:** `Book.__is_borrowed` is private by Python name mangling. `is_available()` reads it and `set_borrowed()` updates it; the library calls the setter after validating loans and returns. Python privacy is a convention, not absolute enforcement; calling the public setter independently could make records inconsistent.
- **Abstraction:** `Member` uses `ABC` and requires `get_borrow_limit()` with `@abstractmethod`; an incomplete `Member` cannot be instantiated.
- **Inheritance and constructors:** Both member subclasses inherit from `Member` and call `super().__init__()` to initialize shared attributes.
- **Polymorphism and overriding:** Both subclasses override `get_borrow_limit()`. `Library.borrow_book()` calls it on a member and Python selects that object's implementation at runtime.
- **Overloading approach:** `search_books(title, author=None)` accepts one or two arguments using a default value. Python does not select methods by signature like traditional overloads in some languages.
- **Aggregation:** `Library.books` and `Library.members` hold references to independent objects. A member's `borrowed_books` list refers to book objects. See [UML.svg](../OOP%20EXAM%20MATERIALS/UML.svg).
- **Lifecycle:** A book starts available in `Book.__init__`, becomes borrowed, becomes available on return, and its in-memory data is discarded when the application ends.

## Project files

`main.py` contains the application; `test_library.py` contains built-in `unittest` tests. The neighboring `OOP EXAM MATERIALS` folder contains `EXAM_PREPARATION.md`, `TEST_RESULTS.md`, and the editable `UML.svg` class diagram.

## Limitations

All information is stored in memory and resets when the program closes. There is no database, login, due date or fine calculation. Each book ID represents one physical copy. Sample records are recreated at startup.

## GitHub preparation

This folder was not a Git repository when inspected. After creating an empty repository on GitHub, run the following in this folder, replacing the URL with your own repository URL:

```text
git init
git add .
git commit -m "Add library borrowing system"
git branch -M main
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
```

Git may ask you to configure your name and email and authenticate. Review the files before pushing. Nothing has been published automatically.
