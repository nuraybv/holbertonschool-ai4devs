# Fix Validation

All fixes were run on macOS. Original buggy files are kept unchanged in `bug_snippets/`.

## Bug 1 – bug1_fixed.py
- **Fix**: `range(len(items) - n, len(items))`
- **Command**: `python3 bug1_fixed.py`
- **Input**: [10,20,30,40,50], n=2
- **Expected Output**: [40, 50]
- **Actual Output**: [40, 50] ✅
- **Input**: [10,20,30,40,50], n=5
- **Expected Output**: [10, 20, 30, 40, 50]
- **Actual Output**: [10, 20, 30, 40, 50] ✅
- **Input**: [10,20,30,40,50], n=0
- **Expected Output**: []
- **Actual Output**: [] ✅
- **Result**: Passed (3 assertions in the file).
- **Manual tweaks**: None.

## Bug 2 – bug2_fixed.js
- **Fix**: removed `- 1` from the return statement.
- **Command**: `node bug2_fixed.js`
- **Input**: [80, 90, 100]
- **Expected Output**: 90
- **Actual Output**: 90 ✅
- **Input**: [70, 75]
- **Expected Output**: 72.5
- **Actual Output**: 72.5 ✅
- **Result**: Passed.
- **Manual tweaks**: None.

## Bug 3 – bug3_fixed.c
- **Fix**: added the missing semicolon after `printf("%d\n", i)`.
- **Command**: `cc bug3_fixed.c -o bug3_fixed && ./bug3_fixed`
- **Input**: print_up_to(5)
- **Expected Output**: 1, 2, 3, 4, 5 (one per line)
- **Actual Output**: 1, 2, 3, 4, 5 (one per line) ✅
- **Result**: Compiles without errors and passed.
- **Manual tweaks**: None.

## Bug 4 – bug4_fixed.py
- **Fix**: `users.get(name)` instead of `users[name]`, and an f-string instead of string + int.
- **Command**: `python3 bug4_fixed.py`
- **Input**: "alice", "bob", "carol"
- **Expected Output**: 30, 25, None
- **Actual Output**: 30, 25, None ✅
- **Input**: next year age for "alice"
- **Expected Output**: Next year: 31
- **Actual Output**: Next year: 31 ✅
- **Result**: Passed.
- **Manual tweaks**: The TypeError only appeared after the KeyError was fixed, so both fixes were applied together.

## Bug 5 – bug5_fixed.js
- **Fix**: `Number(item.price)` before adding.
- **Command**: `node bug5_fixed.js`
- **Input**: prices "12", "3", "25"
- **Expected Output**: Total: 40
- **Actual Output**: Total: 40 ✅
- **Result**: Passed.
- **Manual tweaks**: None.

## Summary
All 5 fixes were tested and produce the expected output.
