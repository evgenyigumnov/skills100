---
name: refactoring
description: Improve existing code structure in small verified steps while preserving behavior.
---
Read conventions, callers, tests, and behavior. Add characterization checks if contracts are unclear.

Choose one issue: duplication, tangled responsibilities, needless coupling, or confirmed dead code. Make a small change that favors clarity over fewer lines or new abstractions.

Preserve outputs, errors, side effects, ordering, and edge cases. Keep refactors separate from feature work and bug fixes.

Run focused and relevant suite checks after each step; inspect the diff. Revert changes that obscure intent or alter behavior.

Report the issue, change, checks, results, and uncertainty.
