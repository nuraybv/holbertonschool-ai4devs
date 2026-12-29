## Bug 1 – bug1.py

**Prompt Used**: "This code doesn't behave as expected. Can you identify and explain the issue and how to fix it?"

**AI Diagnosis**: The loop starts at `len(items) - n + 1`, which skips one element, so only n-1 items are returned. Observed output: `[50]` for n=2 and `[20, 30, 40, 50]` for n=5. For n=0 the result `[]` happens to be correct.

**Suggested Fix**: Start the range at `len(items) - n`, or use slicing: `items[len(items) - n:]`. For n == 0 slicing must be guarded, because `items[len(items):]` returns an empty list (correct), while `items[-0:]` would return the whole list.

**Alternative Fixes Tested**: (1) `range(len(items) - n, len(items))`, (2) `items[len(items) - n:]`.

**Result**: Both fixes work: `last_n_items([10,20,30,40,50], 2)` returns `[40, 50]`, n = 5 returns all items, n = 0 returns `[]`.

## Bug 2 – bug2.js

**Prompt Used**: "This code doesn't behave as expected. Can you identify and explain the issue and how to fix it?"

**AI Diagnosis**: `return sum / numbers.length - 1;` subtracts 1 after the division, so every average is one too low (90 becomes 89).

**Suggested Fix**: Change it to `return sum / numbers.length;`.

**Alternative Fixes Tested**: None.

**Result**: Fix works: `printReport([80, 90, 100])` prints 90 and `printReport([70, 75])` prints 72.5.

## Bug 3 – bug3.c

**Prompt Used**: "This code throws an error. Can you identify and explain the issue and how to fix it?" (with the compiler error: `bug3.c:10:26: error: expected ';' after expression`)

**AI Diagnosis**: The statement `printf("%d\n", i)` inside the loop is missing a semicolon, so the compiler reports a syntax error.

**Suggested Fix**: Write `printf("%d\n", i);`.

**Alternative Fixes Tested**: None.

**Result**: Fix works: the program compiles with `gcc bug3.c -o bug3` and prints 1 to 5, one per line.

## Bug 4 – bug4.py

**Prompt Used**: "This code throws an error. Can you identify and explain the issue and how to fix it?" (with the traceback: `KeyError: 'carol'`; the `TypeError` appears only after the first error is fixed)

**AI Diagnosis**: Two problems. (1) `users[name]` raises `KeyError` when the name does not exist. (2) `"Next year: " + (age + 1)` tries to join a string and an int, which raises `TypeError`.

**Suggested Fix**: (1) Use `users.get(name)` or catch the exception. (2) Convert the number: `"Next year: " + str(age + 1)`.

**Alternative Fixes Tested**: For (1): `users.get(name)` returns `None` and does not crash; `try/except KeyError` also works. For (2): an f-string `f"Next year: {age + 1}"` and `str(age + 1)` both work.

**Result**: All fixes work. `get()` was chosen for (1) because it is shorter, and the f-string for (2) because it is more readable.

## Bug 5 – bug5.js

**Prompt Used**: "This code doesn't behave as expected. Can you identify and explain the issue and how to fix it?"

**AI Diagnosis**: The prices are strings, so `total += item.price` concatenates them. The result is the string `"012325"` instead of the number 40.

**Suggested Fix**: Convert each price to a number: `total += Number(item.price);`.

**Alternative Fixes Tested**: `parseFloat(item.price)` and the unary plus `+item.price`.

**Result**: All three work and print `Total: 40`. `Number()` is the clearest option.
