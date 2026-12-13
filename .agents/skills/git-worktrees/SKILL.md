---
name: git-worktrees
description: Create isolated Git worktrees and branches for independent work.
---
# Git Worktrees

1. Check repository, status, current branch, and worktrees. Confirm path, base, and branch.
2. Protect edits. Create the checkout with `git worktree add <path> -b <branch> <base>`.
3. Work there. Verify root, branch, and that changes stay isolated.
4. Report path, base, branch, status, checks, and cleanup. Use separate worktrees for workers.
5. Remove temporary worktrees after preserving changes; delete unused branches when appropriate.
