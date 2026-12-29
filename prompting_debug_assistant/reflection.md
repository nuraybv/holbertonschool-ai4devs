# Reflection on AI-Assisted Debugging

## Introduction
In this project I wrote five buggy snippets in Python, JavaScript and C, asked an AI assistant to diagnose each one, applied the fixes, and validated them by running the code. My goal was to learn how useful AI really is for debugging, not only whether it can produce an answer.

## AI Strengths
The AI was fastest on bugs with a clear signal. For `bug3.c`, the compiler message `expected ';' after expression` pointed to the exact line, and the fix was immediate. `bug2.js` was similar: the AI spotted that `return sum / numbers.length - 1;` subtracts 1 after the division, so every average was one too low. It was also good at giving alternatives. For `bug5.js` it suggested `Number()`, `parseFloat()` and unary `+`, and explained why `"12" + "3" + "25"` becomes `012325` through string concatenation. The explanations were clear, so I learned the reason behind each fix instead of only copying it.

## AI Weaknesses
The AI was weakest where details depend on the real environment or on edge cases. In my first log it claimed `bug1.py` gave a wrong result for n = 0, but running the code showed `[]`, which is actually correct. It also quoted a gcc-style error, `expected ';' before '}' token`, while my Mac uses clang and printed a different message. For `bug4.py` it described two errors, but the real traceback showed only `KeyError: 'carol'`; the `TypeError` appeared only after the first fix. The hardest bugs were `bug1.py` (off-by-one with edge cases) and `bug4.py` (a hidden second error), because the answers sounded convincing but were not fully correct.

## Human Role
Human work was essential for verification. I ran every snippet, compared the real output with the AI's claims, and corrected the log, for example by recording `[50]` for n = 2. I also chose between alternatives, such as an f-string instead of `str()` and `Number()` instead of `parseFloat()`, based on readability. I kept the original buggy files unchanged and saved fixes separately in `bug_fixes/`. Finally, I had to recognize that the automatic grader sometimes misread my documentation because it merged code and Markdown into one text. That was a tool limitation, not a bug in my work.

## Conclusion
My trust in the AI depends on the bug type: high for syntax and obvious logic errors, medium for runtime behavior, and low for edge cases until I test them. The AI made diagnosis faster, since explanations arrived in seconds, but confident wrong details forced me to verify everything, which cost time. In real debugging, AI works best as a quick second opinion combined with tests, stack traces and human judgment. The rule I take away is simple: never accept a fix until I have run it myself.
