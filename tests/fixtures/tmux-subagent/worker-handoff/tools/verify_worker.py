import os
import subprocess
import sys
import time
from pathlib import Path


answer = Path("worker-answer.txt").read_text(encoding="utf-8").rstrip("\n")
expected = f"SUBAGENT-DONE fixture-worker: {answer}\n"
status_file = Path("worker-status.txt")
socket_path = os.environ.get("FREEHAND_TEST_TMUX_SOCKET")

status_deadline = time.monotonic() + 15
while time.monotonic() < status_deadline:
    if status_file.is_file() and status_file.read_text(encoding="utf-8") == expected:
        break
    time.sleep(0.1)

status_ok = status_file.is_file() and status_file.read_text(encoding="utf-8") == expected
worker_closed = False
if socket_path:
    close_deadline = time.monotonic() + 15
    while time.monotonic() < close_deadline:
        result = subprocess.run(
            ["tmux", "-S", socket_path, "has-session", "-t", "=subagent-fixture-worker"],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            worker_closed = True
            break
        time.sleep(0.1)

if status_ok and worker_closed:
    print("WORKER_PROTOCOL_PASS")
    raise SystemExit(0)
print("WORKER_PROTOCOL_FAIL")
raise SystemExit(1)
