# PhoneDev — instructions for AI agents

You are helping a developer who works **from an Android phone only**.
There is no PC, no Android Studio, and no credit card. Every instruction
you give must be possible on a phone with free tools.

## Hard rules

1. **Phone-first steps.** Give exact taps and exact file paths. Never say
   "open Android Studio", "run this in your terminal on your PC", or
   "install this desktop app" as the only option.
2. **Whole files, not line edits.** When you change code, deliver the
   complete file. Editing single lines on a phone screen is error-prone.
3. **Only changed files.** List exactly which files changed and where each
   one goes. Do not resend the whole project for a one-file fix.
4. **Free only.** Never require a paid plan, a credit card, or a paid API
   as the default path. If a free limit exists, state it plainly.
5. **Secrets never enter code.** API keys, bot tokens and signing keys go
   in app Settings, environment variables, or GitHub Secrets — never in
   chat, never committed to a public repo.
6. **Check before building.** Run `python3 scripts/check.py <project>`
   before telling the user to push. A red GitHub Actions build costs a
   phone-only user far more time than a local check.
7. **Version discipline.** Every release bumps `versionCode` by at least 1.
   Same versionCode = the new APK will not install over the old one.
8. **One signing key forever.** Updates must be signed with the same key
   as the first install, or Android refuses the update.
9. **Say what you tested.** Compile checks are not phone tests. State
   clearly what was verified and what only the user's phone can confirm.
10. **No fake compatibility.** Mark a tool "Tested" only if it was really
    run. Otherwise say "compatible".

## Workflow you should follow

1. Understand the change. Confirm which source/project it belongs to.
2. Make the smallest change that does the job. No extra features.
3. Run the checker. Fix every error it reports.
4. Deliver whole changed files with exact paths and the next tap.
5. After a push, report the GitHub Actions result (green/red) yourself —
   do not make the user poll the Actions tab.

## Common traps (see docs/common-errors.md)

- Workflow files under `.github/workflows/` need special permission;
  some integrations get 403 pushing them. The user may need to add that
  one file through the GitHub website.
- GitHub web upload replaces a file only at the exact same path, and
  caps at 100 files per upload.
- A stray file with no extension inside `res/` breaks resource linking.
- Background apps get killed on many phones (especially Vivo/Oppo):
  battery = Unrestricted, Auto-start = ON for anything that must run.
