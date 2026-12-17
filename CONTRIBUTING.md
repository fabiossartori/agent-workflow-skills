# Contributing to Agent Workflow Skills

New skills and improvements to `scripts/validate_skills.py` are welcome.

## Rules for New Skills
1. Place your skill at `skills/<kebab-case-name>/SKILL.md` with matching YAML `name:` and a clear `description:`.
2. Keep skills vendor-neutral and free of hardcoded user home paths, personal credentials, or proprietary business rules.
3. Run `python scripts/validate_skills.py skills` and `python -m unittest discover -s tests -v` before opening a PR.
