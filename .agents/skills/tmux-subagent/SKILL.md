---
name: tmux-subagent
description: Delegate a bounded task to an isolated tmux worker and return its verified result.
---
# tmux-subagent

1. Give the worker one bounded task with a clear output contract.
2. Run `.agents/skills/tmux-subagent/agent.sh "TASK"`; wait for its result and record its slug.
3. Check the worker exit code and returned content before using it. On timeout or failure, report the slug and error.
4. Close only the worker session after capturing its result; leave the parent tmux server and other sessions running.

For missing task input, request the task before creating a session.
