---
name: bugfix
description: Diagnose a reproducible software failure from logs, reproduce it, and make the smallest verified fix.
---
# Bugfix

Trace logs to the relevant application frame and input.

Run the narrowest regression test before editing; capture its failure.

Patch only the cause. Keep credentials and sensitive values out of commands, diffs, and reports.

Rerun the regression test and relevant suite; inspect the diff.

Report the cause, changed files, commands, and exact results.

If logs, source, or a reproducible test are missing, request them and pause edits.
