<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d0221,35:3b0f6e,70:7c3aed,100:06b6d4&height=240&section=header&text=PhoneDev&fontSize=80&fontColor=ffffff&fontAlignY=38&desc=Build%20Android%20apps%20from%20only%20a%20phone&descAlignY=58&descSize=18&animation=fadeIn" width="100%" alt="PhoneDev header"/>

<a href="https://git.io/typing-svg"><img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=700&size=22&duration=2600&pause=900&color=A78BFA&center=true&vCenter=true&width=720&lines=No+PC.+No+Android+Studio.+No+credit+card.;Template+%E2%80%A2+APK+build+%E2%80%A2+AI+skill+%E2%80%A2+Checker;Your+phone+is+enough.+Start+building+today." alt="Typing intro"/></a>

<p>
  <img src="https://img.shields.io/badge/Android-APK%20build-3DDC84?style=for-the-badge&logo=android&logoColor=white" alt="Android"/>
  <img src="https://img.shields.io/badge/GitHub%20Actions-Automatic%20builds-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions"/>
  <img src="https://img.shields.io/badge/AI%20Skill-Open%20format-7c3aed?style=for-the-badge&logo=openai&logoColor=white" alt="AI Skill"/>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-06b6d4?style=for-the-badge" alt="MIT License"/></a>
  <img src="https://img.shields.io/github/stars/mexoceo/PhoneDev?style=for-the-badge&color=7c3aed&logo=github" alt="Stars"/>
</p>

**Build and release Android apps from only a phone. No PC. No Android Studio. No credit card.**

PhoneDev is a ready-made kit for students who have a phone but no computer:
a working Android app template, a pre-set APK build, an AI skill that teaches
your AI assistant the phone-only workflow, a checker that catches common
mistakes before the build fails, and plain-English guides written for a
phone screen.

</div>

## Who this is for

- Students whose only computer is an Android phone
- Beginners who tried GitHub Actions once, hit a red build, and gave up
- Anyone who wants a real, installable APK without buying a PC first

## What you need

| Needed | Not needed |
| --- | --- |
| A phone with internet | A PC or laptop |
| A free GitHub account | Android Studio |
| 15 minutes | A credit card |

## Three ways to use PhoneDev

### 1. No AI install — easiest
Copy the `template/` folder into your own new GitHub repository, move the
workflow file into place (one step, explained in the guide), and every push
builds your APK automatically on GitHub. Download it from the Actions tab
and install it on your phone.

### 2. Phone AI apps — ChatGPT, Gemini, Claude
Skills cannot be installed inside chat apps, so PhoneDev ships a copy-paste
**Prompt Pack** in `prompts/`. Paste one prompt and the AI follows the
phone-only rules: whole files, exact paths, no PC assumptions.

### 3. AI coding agents — Codex, Claude Code, Copilot, Gemini CLI, Cursor, OpenCode
The `AGENTS.md` file in this repo and the skill in `skills/phone-apk-build/`
teach repo-reading agents how you work: phone only, free tools only, check
before building, never commit secrets.

Compatibility is stated honestly: a tool is marked **Tested** only after it
has really been run with PhoneDev. Everything else is "compatible" by format.

## Install the AI skill

One command installs the skill into your agent (Codex, Claude Code, Cursor,
Copilot, Gemini CLI and more):

```bash
npx skills add mexoceo/PhoneDev
```

Or copy the `skills/phone-apk-build/` folder yourself into the folder your
agent scans:

| Agent | Copy the skill folder into |
| --- | --- |
| Claude Code | `.claude/skills/` in your project, or `~/.claude/skills/` |
| Codex | `.agents/skills/` in your project, or `~/.agents/skills/` |
| Cursor | `.agents/skills/` or `.cursor/skills/` |
| GitHub Copilot | `.github/skills/`, `.agents/skills/` or `.claude/skills/` |
| Gemini CLI | `.gemini/skills/` or `.agents/skills/` |
| OpenCode | `.agents/skills/` |

This repo already contains ready copies in `.agents/skills/` and
`.claude/skills/`, so opening this repo in Codex, Cursor, Copilot,
Gemini CLI or Claude Code picks the skill up with no install step.

Phone AI apps (ChatGPT, Gemini, Claude) cannot install skills. Use the
copy-paste prompts in `prompts/` instead — same rules, no install.

## Quick start (phone browser only)

1. Create a new empty repository on GitHub from your phone browser.
2. Copy everything inside `template/` into it.
3. Move `github-workflows/build-apk.yml` to `.github/workflows/build-apk.yml`.
4. Open the **Actions** tab and watch your first APK build.
5. Download the APK artifact and install it. That is your app.

Full step-by-step with every tap explained: [docs/getting-started.md](docs/getting-started.md)

## What is inside

- `template/` — a small, working Android app (plain Java, no heavy libraries,
  so it builds fast and runs on old phones)
- `template/github-workflows/` — ready APK build + release workflows
- `skills/phone-apk-build/` — the AI skill (open Agent Skills format)
- `prompts/` — copy-paste prompts for ChatGPT, Gemini and Claude phone apps
- `scripts/check.py` — pre-build checker: secret leaks, stale version,
  package mismatch, missing workflow. Plain-English report
- `scripts/rename.py` — safely rename the app name and package together
- `scripts/doctor.py` — Doctor Report: scores your project out of 100
  (README, license, workflow, secrets, version, icon, signing) with a
  plain-English fix for every point lost
- `scripts/bump_version.py` — bump `versionCode` + `versionName` safely
  before a release (dry run first, `--yes` to apply)
- `docs/` — getting started, common errors, renaming guide

## Before you build, run the checker

```bash
python3 scripts/check.py template
```

It tells you exactly what to fix, in plain English, before GitHub gives
you a red build with a scary log.

## How healthy is your project? Run the Doctor

```bash
python3 scripts/doctor.py template
```

The Doctor scores a project out of 100 and names the fix for every point
lost — missing license, workflow not switched on, package still
`com.example.*`, no signing plan. The template itself scores 73/100 on
purpose: those lost points are exactly the steps that make it *your* app.
Before a release, bump the version safely:

```bash
python3 scripts/bump_version.py . --yes
```

## Watch it work

- [How to use PhoneDev (28s demo)](PhoneDev-How-To-Use-Demo.mp4) —
  template to installed APK, step by step
- [Use PhoneDev on any AI (30s demo)](PhoneDev-Use-On-AI-Demo.mp4) —
  prompt paste, idea, whole files back, APK build

## Proof it works

PhoneDev is not theory. Its maintainer builds real apps from a phone:
a [browser](https://github.com/mexoceo/Browser), a file manager,
Telegram bots and games — all without a PC.
The mistakes in `docs/common-errors.md` are real mistakes, already made,
so you do not have to make them.

## Roadmap

- **V1 (this release):** template + APK build + 1 skill + prompt pack + checker + guides
- **V2 (in progress):** Doctor Report ✅ (2026-12-17), version-bump helper ✅,
  rename wizard, three templates (Lite Java, Kotlin Compose, Web-to-APK)
- **V3:** F-Droid / Obtainium friendly releases, Play Store preparation,
  phone-debugging skill, showcase of apps built with PhoneDev

## Contributing

Issues and pull requests are welcome — especially new common errors you hit
on your phone, with the fix. See [CONTRIBUTING.md](CONTRIBUTING.md).

If PhoneDev helped you ship your first APK from a phone, a star helps other
phone-only students find it.

## License

MIT — free to use, copy and build on. See [LICENSE](LICENSE).

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:06b6d4,50:7c3aed,100:0d0221&height=110&section=footer&animation=fadeIn" width="100%" alt="Footer"/>

**Made by [Mexo](https://github.com/mexoceo), from a phone. ⭐ Star it if it helped you ship your first APK.**

</div>
