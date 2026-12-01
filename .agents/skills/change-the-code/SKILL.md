---
name: change-the-code
description: Use before any change to this repository's code. The order of work that keeps changes small, tested and reviewable.
---

1. Read `AGENTS.md` and the files you will touch. Search for an existing helper before writing one.
2. Write the failing test first, including the failure path.
3. Make the smallest change that passes it. One concern per change.
4. Run the whole test suite. Report the exact command and result.
5. If the change touches a check, a permission or a limit, stop: that is its own reviewed change.
6. Hand back with the summary format in `AGENTS.md`.
