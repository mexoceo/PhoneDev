# Contributing to PhoneDev

PhoneDev exists for students building from a phone. Contributions that
help them most:

- **A common error you really hit** on your phone, with the exact fix
  (add it to `docs/common-errors.md`)
- **A tested improvement** to the template, checker, or workflows
- **Guide fixes** — if a step confused you on a phone screen, it will
  confuse the next student too

## Rules

1. Keep everything free: no paid tool or card may become required.
2. Keep the template light: plain Java, no heavy libraries by default.
3. Test before you claim: say what you ran and what you did not.
4. English in project files, simple words. Many readers are beginners.
5. Never commit secrets, keystores with real passwords, or API keys.

Open an issue first for big changes so we can agree on the shape.

After editing the skill in `skills/phone-apk-build/`, run
`python3 scripts/sync_skills.py` so the `.agents/skills/` and
`.claude/skills/` copies stay identical, then run the tests:
`python3 tests/test_check.py`. Also run
`python3 scripts/doctor.py .` — the kit should stay at 100/100.
