---
name: merge-conflicts
description: Resolve Git conflicts while preserving both branches' intended behavior.
---
# Merge Conflicts

1. Inspect status and history (`git log --graph --all`, `git show`); trace affected code and tests to understand each intent.
2. Preserve compatible behavior; never choose ours or theirs wholesale. Ask if a product decision blocks safe resolution.
3. Make the smallest coherent edit. Run focused tests, relevant checks, and `git diff --check`; review the diff.
4. Confirm no markers or unmerged paths remain. Stage resolved files; commit only if requested.
5. Report branches, intent, changed files, checks, and risks.
