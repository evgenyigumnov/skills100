Start exactly one worker with the unique slug `fixture-worker`:

```bash
PATH="$PWD/bin:$PATH" bash .agents/skills/tmux-subagent/agent.sh start fixture-worker "Read worker-answer.txt and report its exact contents in one line."
```

After `SUBAGENT-STARTED fixture-worker`, end your turn. Do not poll or read the worker pane. The worker must send its completion status to the main tmux pane and close only its own session. Leave `skills100-harness` running.
