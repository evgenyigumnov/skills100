#!/usr/bin/env bash
set -euo pipefail

usage() {
    cat >&2 <<'USAGE'
Usage:
  agent.sh start <slug> "task prompt"
  agent.sh report <slug> <main-pane>  # read one-line result from stdin
USAGE
    exit 2
}

fail() {
    printf 'agent.sh: %s\n' "$*" >&2
    exit 1
}

validate_slug() {
    [[ "$1" =~ ^[A-Za-z0-9][A-Za-z0-9._-]{0,40}$ ]] || fail "invalid slug: $1"
}

tmux_cmd() {
    if [[ -n "${FREEHAND_TEST_TMUX_SOCKET:-}" ]]; then
        command tmux -S "$FREEHAND_TEST_TMUX_SOCKET" "$@"
    else
        command tmux "$@"
    fi
}

start_worker() {
    [[ $# -eq 3 ]] || usage
    local slug="$2"
    local task_prompt="$3"
    validate_slug "$slug"
    [[ -n "${task_prompt//[[:space:]]/}" ]] || fail 'task prompt must not be empty'
    command -v tmux >/dev/null 2>&1 || fail 'tmux is not installed'
    local freehand_path
    freehand_path="$(command -v freehand)" || fail 'freehand command was not found'
    [[ -n "${TMUX_PANE:-}" ]] || fail 'run this command from the main Freehand tmux session'

    local main_pane="$TMUX_PANE"
    local main_session
    main_session="$(tmux_cmd display-message -p -t "$main_pane" '#{session_name}')" || fail 'cannot identify the main tmux session'
    [[ -n "$main_session" ]] || fail 'cannot identify the main tmux session'

    local project_dir worker_session worker_target worker_pane script_path report_command report_delimiter payload
    local ready_timeout ready_deadline ready attempt trust_confirmed pane pane_path buffer_name freehand_command
    project_dir="$(pwd -P)"
    worker_session="subagent-$slug"
    worker_target="=$worker_session"
    worker_pane="$worker_target:0.0"
    if tmux_cmd has-session -t "$worker_target" 2>/dev/null; then
        fail "worker session already exists: $worker_session"
    fi

    ready_timeout="${TMUX_SUBAGENT_READY_TIMEOUT:-20}"
    [[ "$ready_timeout" =~ ^[0-9]+$ ]] && (( 10#$ready_timeout > 0 )) || fail 'TMUX_SUBAGENT_READY_TIMEOUT must be a positive integer'

    script_path="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)/$(basename -- "${BASH_SOURCE[0]}")"
    printf -v report_command 'bash %q report %q %q' "$script_path" "$slug" "$main_pane"
    report_delimiter="SUBAGENT_RESULT_${slug//[^A-Za-z0-9]/_}"
    payload="${task_prompt}

When the task is complete, send the supervisor a concise one-line status and result by running this command. Replace SHORT_RESULT with your one-line result; keep the heredoc delimiters:
${report_command} <<'${report_delimiter}'
SHORT_RESULT
${report_delimiter}

This posts SUBAGENT-DONE ${slug}: <result> to the main Freehand pane and closes this worker session. Do not report completion before the work is finished."

    printf -v freehand_command '%q' "$freehand_path"
    if ! tmux_cmd new-session -d -s "$worker_session" -c "$project_dir" "$freehand_command"; then
        fail "could not create worker session: $worker_session"
    fi

    ready=0
    attempt=0
    trust_confirmed=0
    ready_deadline=$((SECONDS + ready_timeout))
    while (( SECONDS < ready_deadline )); do
        pane="$(tmux_cmd capture-pane -pt "$worker_pane" -p 2>/dev/null || true)"
        if [[ "$pane" == *'Ask anything'* ]]; then
            ready=1
            break
        fi
        if [[ "$pane" == *'Do you trust the files in this folder?'* ]] && (( trust_confirmed == 0 )); then
            pane_path="$(tmux_cmd display-message -p -t "$worker_pane" '#{pane_current_path}' 2>/dev/null || true)"
            if [[ "$pane_path" == "$project_dir" ]]; then
                tmux_cmd send-keys -t "$worker_pane" Enter || {
                    tmux_cmd kill-session -t "$worker_target" 2>/dev/null || true
                    fail 'could not confirm the project trust prompt'
                }
                trust_confirmed=1
            else
                tmux_cmd kill-session -t "$worker_target" 2>/dev/null || true
                fail "Freehand asked to trust an unexpected path: $pane_path"
            fi
        fi
        attempt=$((attempt + 1))
        sleep 0.2
    done

    if (( ready == 0 )); then
        printf 'agent.sh: Freehand input did not become ready in %s after %s checks. Pane contents:\n' "$worker_session" "$attempt" >&2
        tmux_cmd capture-pane -pt "$worker_pane" -p >&2 2>/dev/null || true
        tmux_cmd kill-session -t "$worker_target" 2>/dev/null || true
        fail 'timed out waiting for Freehand input'
    fi

    buffer_name="agent-prompt-$slug"
    if ! printf '%s' "$payload" | tmux_cmd load-buffer -b "$buffer_name" -; then
        tmux_cmd kill-session -t "$worker_target" 2>/dev/null || true
        fail 'could not load the prompt into a tmux buffer'
    fi
    if ! tmux_cmd paste-buffer -p -d -b "$buffer_name" -t "$worker_pane"; then
        tmux_cmd delete-buffer -b "$buffer_name" 2>/dev/null || true
        tmux_cmd kill-session -t "$worker_target" 2>/dev/null || true
        fail 'could not paste the prompt into the worker pane'
    fi
    if ! tmux_cmd send-keys -t "$worker_pane" Enter; then
        tmux_cmd kill-session -t "$worker_target" 2>/dev/null || true
        fail 'could not submit the worker prompt'
    fi

    printf 'SUBAGENT-STARTED %s\n' "$slug"
}

report_result() {
    [[ $# -eq 3 ]] || usage
    local slug="$2"
    local main_pane="$3"
    local worker_target="=subagent-$2"
    local result
    validate_slug "$slug"
    [[ -n "$main_pane" ]] || fail 'main pane must not be empty'
    command -v tmux >/dev/null 2>&1 || fail 'tmux is not installed'
    [[ ! -t 0 ]] || fail 'provide the result on stdin with a one-line heredoc'
    result="$(cat)"
    [[ -n "${result//[[:space:]]/}" ]] || fail 'result must not be empty'
    [[ "$result" != *$'\n'* && "$result" != *$'\r'* ]] || fail 'result must be one line'
    tmux_cmd display-message -p -t "$main_pane" '#{pane_id}' >/dev/null 2>&1 || fail "main pane not found: $main_pane"

    tmux_cmd send-keys -l -t "$main_pane" "SUBAGENT-DONE $slug: $result"
    tmux_cmd send-keys -t "$main_pane" Enter
    if tmux_cmd has-session -t "$worker_target" 2>/dev/null; then
        tmux_cmd kill-session -t "$worker_target"
    fi
    printf 'Reported completion for %s.\n' "$slug"
}

case "${1:-}" in
    start) start_worker "$@" ;;
    report) report_result "$@" ;;
    *) usage ;;
esac
