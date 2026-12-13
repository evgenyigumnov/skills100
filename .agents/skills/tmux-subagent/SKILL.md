---
name: tmux-subagent
description: Start Freehand workers through tmux and receive status in the main session.
---

Run in the main Freehand tmux pane. Start one worker with a unique slug:

```bash
bash .agents/skills/tmux-subagent/agent.sh start <slug> "TASK"
```

The helper starts `freehand` without `-p`, then pastes the prompt through tmux. Confirm trust only if the shown path is the project root. After `SUBAGENT-STARTED`, end your turn and wait for `SUBAGENT-DONE <slug>: <result>` in the main pane; do not poll. Review and verify the report. If needed, start another worker and wait for its report.
