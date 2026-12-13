# Freehand Skills 100

Eight short project skills live in `.agents/skills/`. Each `SKILL.md` is limited to 100 words and has fixed test cases under `tests/`.

## Requirements

- Python 3 with its standard library; this repository has no Python packages to install.
- Freehand CLI with a working provider for executor and LLM-judge runs.
- tmux for the `tmux-subagent` skill and its isolated-session test.

Verified in this workspace: Python 3.14.4, Freehand CLI 0.1.5, and tmux 3.6. Check the installed tools with:

```bash
python3 --version
freehand --version
tmux -V
freehand status
```

Run Freehand from the repository root and trust the folder when prompted so it loads project skills. Confirm discovery with `freehand skills`.

## Run checks

```bash
python3 scripts/check_skill_words.py
python3 -m unittest discover -s tests -v
python3 scripts/test_skills.py --all
```

Run one skill's end-to-end cases with `python3 scripts/test_skills.py --skill bugfix`, replacing `bugfix` with a directory under `.agents/skills/`. The runner checks skill discovery, starts `freehand --json -p -`, applies exact CPU oracles, and starts a separate Freehand judge for criteria assigned to `llm`. A Freehand launch or judge error fails the case.

Python tests and the word checker need no provider credentials. End-to-end runs require Freehand authentication and a trusted repository folder. Only the `tmux-subagent` cases require tmux.

## Test data and reports

Each case has `prompt.md` and `expected.json`; fixtures are copied into an isolated temporary workspace. Every criterion has one judge: `cpu` compares evidence with an exact oracle, while `llm` uses only its assigned rubric and captured evidence.

Reports are written to `artifacts/test-runs/<UTC timestamp>-<pid>/`. `report.json` contains the overall and per-case verdicts. Each case directory contains its evidence, runtime snapshot, executor and judge output, expected data, and `verdict.json`. The artifacts are retained after the temporary workspace is removed.
