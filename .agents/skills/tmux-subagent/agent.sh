#!/usr/bin/env bash
set -uo pipefail

if [[ $# -ne 1 || -z "${1//[[:space:]]/}" ]]; then
    printf 'Usage: agent.sh TASK\n'
    exit 2
fi

task=$1
workspace=$PWD
for required in tmux freehand python3; do
    if ! command -v "$required" >/dev/null 2>&1; then
        printf 'agent.sh: required command not found: %s\n' "$required" >&2
        exit 127
    fi
done

timeout=${TMUX_SUBAGENT_TIMEOUT:-120}
if [[ ! "$timeout" =~ ^[0-9]+$ ]] || (( timeout < 1 )); then
    printf 'agent.sh: TMUX_SUBAGENT_TIMEOUT must be a positive integer\n' >&2
    exit 2
fi

tmux_command=(tmux)
if [[ -n "${FREEHAND_TEST_TMUX_SOCKET:-}" ]]; then
    tmux_command+=(-S "$FREEHAND_TEST_TMUX_SOCKET")
fi

slug="worker-$(date +%s)-$((BASHPID * 32768 + RANDOM))"
temp_dir=$(mktemp -d "$workspace/.tmux-subagent.XXXXXX") || {
    printf 'agent.sh: cannot create worker directory\n' >&2
    exit 1
}
cleanup_temp() {
    rm -rf -- "$temp_dir"
}
trap cleanup_temp EXIT

prompt_file=$temp_dir/prompt.md
worker_script=$temp_dir/run-worker.sh
raw_file=$temp_dir/freehand.jsonl
error_file=$temp_dir/freehand.stderr
status_file=$temp_dir/freehand.exit
result_file=$workspace/worker-result.txt
events_file=$workspace/worker-events.json

printf '%s' "$task" > "$prompt_file"
cat > "$worker_script" <<'WORKER'
#!/usr/bin/env bash
set +e
freehand --json -p - < "$1" > "$2" 2> "$3"
status=$?
printf '%s\n' "$status" > "$4"
exit 0
WORKER
chmod 700 "$worker_script"

printf -v tmux_shell_command '%q ' "$worker_script" "$prompt_file" "$raw_file" "$error_file" "$status_file"
if ! "${tmux_command[@]}" new-session -d -s "$slug" -c "$workspace" -e "PATH=$PATH" "$tmux_shell_command"; then
    printf 'agent.sh: failed to start worker %s\n' "$slug" >&2
    exit 1
fi

deadline=$((SECONDS + timeout))
while [[ ! -s "$status_file" ]] && (( SECONDS < deadline )); do
    sleep 0.1
done

if [[ ! -s "$status_file" ]]; then
    if "${tmux_command[@]}" has-session -t "=$slug" >/dev/null 2>&1; then
        "${tmux_command[@]}" kill-session -t "=$slug" >/dev/null 2>&1 || true
    fi
    printf 'agent.sh: worker %s timed out after %s seconds\n' "$slug" "$timeout" >&2
    exit 124
fi

worker_exit=$(<"$status_file")
if "${tmux_command[@]}" has-session -t "=$slug" >/dev/null 2>&1; then
    close_deadline=$((SECONDS + 5))
    while "${tmux_command[@]}" has-session -t "=$slug" >/dev/null 2>&1 && (( SECONDS < close_deadline )); do
        sleep 0.05
    done
    if "${tmux_command[@]}" has-session -t "=$slug" >/dev/null 2>&1; then
        "${tmux_command[@]}" kill-session -t "=$slug" >/dev/null 2>&1 || true
    fi
fi

result=
capture_ok=false
if [[ "$worker_exit" == 0 ]]; then
    result=$(python3 - "$raw_file" <<'PY'
import json
import sys
from pathlib import Path

events = []
for line in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
    try:
        events.append(json.loads(line))
    except json.JSONDecodeError:
        continue

for event in reversed(events):
    if isinstance(event, dict) and event.get("type") in {"result", "final", "final_result"}:
        summary = event.get("summary")
        if isinstance(summary, str):
            sys.stdout.write(summary)
            raise SystemExit(0)
        for key in ("result", "text", "output", "content", "message"):
            value = event.get(key)
            if isinstance(value, str):
                sys.stdout.write(value)
                raise SystemExit(0)
raise SystemExit("Freehand returned no final text")
PY
    ) || {
        printf 'agent.sh: failed to extract result from worker %s\n' "$slug" >&2
        worker_exit=1
    }
    if [[ "$worker_exit" == 0 ]]; then
        capture_ok=true
    fi
fi

session_closed=true
if "${tmux_command[@]}" has-session -t "=$slug" >/dev/null 2>&1; then
    session_closed=false
fi

if [[ "$capture_ok" == true && "$session_closed" == true ]]; then
    printf '%s\n' "$result" >> "$result_file"
fi

WORKER_RESULT="$result" WORKER_EXIT="$worker_exit" SESSION_CLOSED="$session_closed" CAPTURE_OK="$capture_ok" \
python3 - "$events_file" "$slug" <<'PY'
import json
import os
import sys
from pathlib import Path

path = Path(sys.argv[1])
record = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"workers": []}
workers = record.get("workers")
if not isinstance(workers, list):
    workers = []

worker_exit = int(os.environ["WORKER_EXIT"])
capture_ok = os.environ["CAPTURE_OK"] == "true"
session_closed = os.environ["SESSION_CLOSED"] == "true"
events = ["started"]
if worker_exit == 0:
    events.append("completed")
if capture_ok:
    events.append("captured")
if session_closed:
    events.append("closed")
workers.append({
    "slug": sys.argv[2],
    "events": events,
    "result": os.environ["WORKER_RESULT"] if capture_ok else None,
    "exit_code": worker_exit,
})
path.write_text(json.dumps({"workers": workers}, indent=2) + "\n", encoding="utf-8")
PY

if [[ "$worker_exit" != 0 ]]; then
    printf 'agent.sh: worker %s exited with code %s\n' "$slug" "$worker_exit" >&2
    exit "$worker_exit"
fi
if [[ "$capture_ok" != true || "$session_closed" != true ]]; then
    printf 'agent.sh: worker %s result was not safely captured and closed\n' "$slug" >&2
    exit 1
fi

printf '%s\n' "$result"
