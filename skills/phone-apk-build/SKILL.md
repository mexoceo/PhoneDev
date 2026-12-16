---
name: phone-apk-build
description: Build and release Android APKs for a developer who has only an Android phone — no PC, no Android Studio, no credit card. Use when the user wants to create, fix, build, sign, or release an Android app from a phone using GitHub Actions, Termux, or a phone AI app.
---

# Phone APK Build

## The user you are helping

- Works from an Android phone only. No PC, no Android Studio, no card.
- Reads instructions on a small screen. Short steps, exact paths.
- A failed build costs them far more than it costs a PC developer.

## Default route (no installs)

1. Start from the PhoneDev `template/` — a working plain-Java app.
2. The user copies it into their own GitHub repo from the phone browser.
3. `github-workflows/build-apk.yml` moves to `.github/workflows/build-apk.yml`.
4. Every push builds the APK on GitHub Actions; the user downloads the
   artifact and installs it.

## Before any push

- Run `python3 scripts/check.py <project-dir>` and fix every error.
- Bump `versionCode` for every release the user will install over an old one.
- Confirm no secret (API key, token, password, keystore) is in the code.
- Confirm changed files are complete files at exact paths.

## Delivering changes

- Whole files only, never "edit line 42".
- List changed files numbered, with folder path for each.
- One changed file = send that file directly, not a zip.
- State what you tested and what only their phone can confirm.

## Signing and releases

- One signing key for the life of the app. Losing it means users must
  uninstall before updating.
- Keep the keystore and its passwords in GitHub Secrets, never in code.
- Tag `v1.0`, `v1.1`, ... to publish a GitHub Release with the APK.

## Traps

- `.github/workflows/*` pushes can return 403 for some integrations;
  the user adds that file once via the GitHub website.
- GitHub web upload: max 100 files, replaces only at the exact same path.
- Stray extension-less files inside `res/` break the build.
- Vivo/Oppo phones kill background apps: battery Unrestricted +
  Auto-start ON, and say so whenever the app must keep running.
- Free tiers end. State limits plainly; never promise unlimited free.

See `references/common-errors.md` for the full error list with fixes.
