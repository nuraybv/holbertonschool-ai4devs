## Bug 1 – bug1.py
**Intended Behavior**: Return the last n items of a list.
**Issue Type**: Off-by-one error.
**Notes**: The range starts at `len(items) - n + 1`, so only n-1 items are returned. It also gives wrong results when n == 0.

## Bug 2 – bug2.js
**Intended Behavior**: Return the average of an array of numbers.
**Issue Type**: Logical error.
**Notes**: The function subtracts 1 from the result, so every average is off by one.

## Bug 3 – bug3.c
**Intended Behavior**: Print the numbers from 1 to n, one per line.
**Issue Type**: Syntax error.
**Notes**: The `printf` statement is missing a semicolon, so the program does not compile.

## Bug 4 – bug4.py
**Intended Behavior**: Look up a user's age by name and print it, then print the age next year.
**Issue Type**: Runtime exception.
**Notes**: Looking up a missing key ("carol") raises `KeyError`. Concatenating a string with an int raises `TypeError`.

## Bug 5 – bug5.js
**Intended Behavior**: Return the total price of all items in a cart.
**Issue Type**: Misuse of data types.
**Notes**: Prices are strings, so `+=` concatenates them ("01225" style) instead of adding numbers. They must be converted with `Number()` or `parseFloat()`.
