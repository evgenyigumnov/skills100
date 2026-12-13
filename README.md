# Freehand Skills 100

Languages: **English** | [Русский](README.ru.md) | [Español](README.es.md) | [中文](README.zh.md) | [हिन्दी](README.hi.md) | [Français](README.fr.md) | [العربية](README.ar.md)

Thirteen short project skills live in `.agents/skills/`. Each `SKILL.md` is limited to 100 words and has fixed test cases under `tests/`.

## Install a skill

Install an individual skill with the [`skills` CLI](https://github.com/vercel-labs/skills):

| Skill | Command | Description |
| --- | --- | --- |
| [`architecture`](.agents/skills/architecture/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill architecture` | Design new system architecture and analyze module boundaries, dependencies, coupling, and testability. |
| [`bugfix`](.agents/skills/bugfix/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill bugfix` | Reproduce a software failure from logs and make the smallest verified fix. |
| [`git-worktrees`](.agents/skills/git-worktrees/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill git-worktrees` | Create isolated Git worktrees and branches for independent development and experiments. |
| [`grill-me`](.agents/skills/grill-me/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill grill-me` | Ask focused questions to uncover decision-critical unknowns before recommending a solution. |
| [`handoff`](.agents/skills/handoff/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill handoff` | Prepare an evidence-based handoff another engineer can continue. |
| [`merge-conflicts`](.agents/skills/merge-conflicts/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill merge-conflicts` | Resolve Git conflicts while preserving both branches' intent and verifying the result. |
| [`prototype`](.agents/skills/prototype/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill prototype` | Build a minimal executable prototype to test a technical or product hypothesis. |
| [`receiving-code-review`](.agents/skills/receiving-code-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill receiving-code-review` | Assess review feedback against source, tests, and evidence. |
| [`research`](.agents/skills/research/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill research` | Verify research against primary sources and save linked findings. |
| [`tdd`](.agents/skills/tdd/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tdd` | Drive a behavior change with a failing public test before implementation. |
| [`tmux-subagent`](.agents/skills/tmux-subagent/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tmux-subagent` | Start an interactive worker and receive its completion message in the main tmux session. |
| [`verification-before-completion`](.agents/skills/verification-before-completion/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill verification-before-completion` | Verify completed work and report results from recorded evidence. |
| [`writing-plans`](.agents/skills/writing-plans/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill writing-plans` | Draft implementation plans grounded in repository evidence. |

## Recommended project rule

To make verification consistent, add a rule like this to the repository's `AGENTS.md`:

```md
- Always use `verification-before-completion` before completing changes.
```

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

Run the main Freehand from inside tmux and from the repository root. Trust the folder when prompted so it loads project skills. Confirm discovery with `freehand skills`.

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
