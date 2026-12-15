# Executed testing evidence

Executed `python -B -m unittest -v test_library`: 8 tests passed. The tests exercised the methods and a subprocess running the menu. Results below describe those actual checks; they are not claims of separate human testing.

| Scenario | Expected result | Actual result | Result |
|---|---|---|---|
| Add book and repeat ID | Add succeeds; duplicate rejected | Both messages matched | Pass |
| Register student and staff; invalid data | Both register; duplicate, empty ID and invalid type rejected | Messages matched | Pass |
| Borrow available book and borrow it again | First succeeds; repeat and other-member attempt rejected | Messages and status matched | Pass |
| Exceed student and staff limits | Reject third student book and fourth staff book | Both rejected | Pass |
| Return book and attempt wrong-member return | Correct return succeeds and restores availability; wrong member rejected | Messages and status matched | Pass |
| Search title and optional author | Matching results shown; missing or empty search handled | Results matched | Pass |
| Invalid book and member IDs | Clear errors for borrow and return | Errors matched | Pass |
| View books and current loans | Records shown, empty loans message after return | Output matched | Pass |
| Invalid menu option and normal exit | Error displayed, program continues and exits | Output matched | Pass |
| Input ends during an action | Friendly message, clean exit | Output matched; exit code 0 | Pass |
| Abstract member and limits | Member cannot be instantiated; limits are 2 and 3 | Checks matched | Pass |

To repeat: `python -B -m unittest -v test_library`.
