---
name: verification-before-completion
description: Verify relevant work before reporting completion, and base claims on recorded evidence.
---
# Verification Before Completion

1. Identify and run the complete verification command for the changed work.
2. Capture exact stdout, stderr, and exit code; preserve nonzero codes.
3. Inspect results. Fix failures, then rerun the complete checks.
4. Report commands, outcomes, and remaining gaps from saved evidence only.
5. Never claim a check passed if it failed, returned nonzero, or was not run.
