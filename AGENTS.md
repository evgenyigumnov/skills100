# Agent Instructions

1. Keep every `SKILL.md` you create or edit at 100 words or fewer.
2. For every modification, run all tests listed in `README.md` that are relevant to the changed files or behavior. For any skill change, this includes its end-to-end cases via `python3 scripts/test_skills.py --skill <skill-name>`; update cases that encode outdated behavior.
3. Always use `verification-before-completion` before completing any changes.
4. When adding a skill, use `tdd`: add its end-to-end cases first, confirm they fail for the intended reason, then implement the skill and rerun the cases.
