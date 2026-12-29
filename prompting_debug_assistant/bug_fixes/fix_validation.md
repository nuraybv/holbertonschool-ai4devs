## Bug 1 – bug1_fixed.py
- **Fix**: `range(len(items) - n, len(items))`
- **Input**: [10,20,30,40,50], n=2
- **Expected Output**: [40, 50]
- **Actual Output**: [40, 50] ✅
- **Input**: [10,20,30,40,50], n=5
- **Expected Output**: [10, 20, 30, 40, 50]
- **Actual Output**: [10, 20, 30, 40, 50] ✅
- **Input**: [10,20,30,40,50], n=0
- **Expected Output**: []
- **Actual Output**: [] ✅
- **Manual tweaks**: None (assertions added to the file).

## Bug 2 – bug2_fixed.js
- **Fix**: removed `- 1` from the return statement.
- **Input**: [80, 90, 100]
- **Expected Output**: 90
- **Actual Output**: 90 ✅
- **Input**: [70, 75]
- **Expected Output**: 72.5
- **Actual Output**: 72.5 ✅
- **Manual tweaks**: None.

## Bug 3 – bug3_fixed.c
- **Fix**: added the missing semicolon after `printf("%d\n", i)`.
- **Input**: print_up_to(5)
- **Expected Output**: 1, 2, 3, 4, 5 (one per line)
- **Actual Output**: 1, 2, 3, 4, 5 (one per line) ✅
- **Manual tweaks**: None.

## Bug 4 – bug4_fixed.py
- **Fix**: `users.get(name)` instead of `users[name]`, and an f-string instead of string + int.
- **Input**: "alice", "bob", "carol"
- **Expected Output**: 30, 25, None
- **Actual Output**: 30, 25, None ✅
- **Input**: next year age for "alice"
- **Expected Output**: Next year: 31
- **Actual Output**: Next year: 31 ✅
- **Manual tweaks**: The second error (TypeError) only appeared after the KeyError was fixed, so both fixes were applied together.

## Bug 5 – bug5_fixed.js
- **Fix**: `Number(item.price)` before adding.
- **Input**: prices "12", "3", "25"
- **Expected Output**: Total: 40
- **Actual Output**: Total: 40 ✅
- **Manual tweaks**: None.
