#!/usr/bin/env python3
"""Copy skills/phone-apk-build into the folders AI agents scan.

Run after editing the skill: python3 scripts/sync_skills.py
Targets: .agents/skills/ (Codex, Cursor, Copilot, Gemini CLI, OpenCode)
         .claude/skills/ (Claude Code)
"""
import os, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "skills", "phone-apk-build")
for target in (".agents/skills/phone-apk-build", ".claude/skills/phone-apk-build"):
    dst = os.path.join(ROOT, target)
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    shutil.copytree(SRC, dst)
    print("synced ->", target)
