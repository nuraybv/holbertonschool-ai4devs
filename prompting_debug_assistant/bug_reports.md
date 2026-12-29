# Bug Reports

## Bug Report – bug1.py
- **File name**: bug1.py (fixed: bug_fixes/bug1_fixed.py)
- **Summary**: Off-by-one error. `last_n_items` returns n-1 items instead of n.
- **Root Cause**: The loop starts at `len(items) - n + 1`, so one element is skipped.
- **Resolution**:
  - AI suggestion: start the range at `len(items) - n`.
  - Manual edits: added assertions for n=2, n=5 and n=0.
  - Before: `range(len(items) - n + 1, len(items))`
  - After: `range(len(items) - n, len(items))`
- **Lesson Learned**: Always test edge cases (n equal to the list length, n = 0). A result that looks correct for n=0 can hide a wrong formula.

## Bug Report – bug2.js
- **File name**: bug2.js (fixed: bug_fixes/bug2_fixed.js)
- **Summary**: Logical error. The average is always 1 lower than expected (89 instead of 90).
- **Root Cause**: `return sum / numbers.length - 1;` subtracts 1 after the division.
- **Resolution**:
  - AI suggestion: remove `- 1`.
  - Manual edits: none.
  - Before: `return sum / numbers.length - 1;`
  - After: `return sum / numbers.length;`
- **Lesson Learned**: A program that runs without errors can still be wrong. Check results against a value computed by hand.

## Bug Report – bug3.c
- **File name**: bug3.c (fixed: bug_fixes/bug3_fixed.c)
- **Summary**: Syntax error. The program does not compile (`expected ';' after expression`).
- **Root Cause**: Missing semicolon after `printf("%d\n", i)`.
- **Resolution**:
  - AI suggestion: add the semicolon.
  - Manual edits: none.
  - Before: `printf("%d\n", i)`
  - After: `printf("%d\n", i);`
- **Lesson Learned**: Read the compiler message and line number first. It usually points directly at the problem.

## Bug Report – bug4.py
- **File name**: bug4.py (fixed: bug_fixes/bug4_fixed.py)
- **Summary**: Runtime exceptions: `KeyError: 'carol'` and a hidden `TypeError` (string + int).
- **Root Cause**: `users[name]` fails for a missing key, and `"Next year: " + (age + 1)` joins a string with an integer.
- **Resolution**:
  - AI suggestion: use `users.get(name)` and convert the number to text.
  - Manual edits: chose an f-string (`f"Next year: {age + 1}"`) as the more readable option.
  - Before: `return users[name]` and `"Next year: " + (age + 1)`
  - After: `return users.get(name)` and `f"Next year: {age + 1}"`
- **Lesson Learned**: A crash hides later errors. The TypeError appeared only after the KeyError was fixed, so re-run the code after every fix.

## Bug Report – bug5.js
- **File name**: bug5.js (fixed: bug_fixes/bug5_fixed.js)
- **Summary**: Misuse of data types. The total printed `012325` instead of 40.
- **Root Cause**: Prices are strings, so `+=` concatenates them instead of adding numbers.
- **Resolution**:
  - AI suggestion: convert with `Number()` (alternatives: `parseFloat()`, unary `+`).
  - Manual edits: chose `Number()` as the clearest option.
  - Before: `total += item.price;`
  - After: `total += Number(item.price);`
- **Lesson Learned**: Data from user input is usually a string. Convert types explicitly before doing math in JavaScript.
