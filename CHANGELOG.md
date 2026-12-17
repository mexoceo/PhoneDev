# Changelog

## 2026-12-17 — Doctor Report + version bump
- New `scripts/doctor.py`: scores an app project or this kit out of 100
  with a plain-English fix for every point lost (template: 73/100,
  kit repo: 100/100 — both tested)
- New `scripts/bump_version.py`: versionCode +1 and versionName
  patch/minor/major, dry run first
- Demo videos added to the repo root; README demo links now work
- Template ships its own `.gitignore` (keystores, .env, build junk)
- Template build workflow cancels stale runs and uses read-only permissions
- Checker now also scans `.env` and `key.properties` for secrets
- Added pull request template and Dependabot config (weekly, template deps)
- Tests extended: doctor scoring, secret in `.env`, version bump

## 2026-12-16 — V1, first release
- Working Android app template (plain Java, light, old-phone friendly)
- Ready GitHub Actions APK build and release workflows
- PhoneDev AI skill (`skills/phone-apk-build/`) + AGENTS.md
- Copy-paste Prompt Pack for ChatGPT, Gemini and Claude phone apps
- Pre-build checker (`scripts/check.py`) with plain-English report
- Rename helper (`scripts/rename.py`)
- Getting-started, common-errors and renaming guides
