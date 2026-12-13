---
name: tdd
description: Drive a behavior change with a failing public test before implementation.
---
# TDD

1. Clarify the expected behavior. Ask first when outputs, boundaries, or rounding rules are unresolved.
2. Add a focused test through the public API with explicit expected values; avoid implementation details.
3. Run it and confirm RED for the intended reason. Record the command and result.
4. Make the smallest change that satisfies the test.
5. Rerun the focused test and full suite; require GREEN, inspect the diff, and report exact commands and results.
