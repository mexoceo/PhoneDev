#!/usr/bin/env python3
"""Tests for scripts/check.py and scripts/rename.py. Run: python3 tests/test_check.py"""
import os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def run(*args):
    return subprocess.run([sys.executable, *args], capture_output=True, text=True)

def main():
    failures = []
    # 1. Template passes the checker
    r = run(os.path.join(ROOT, "scripts/check.py"), os.path.join(ROOT, "template"))
    if r.returncode != 0:
        failures.append(f"template should pass checker:\n{r.stdout}")
    # 2. A planted secret fails the checker
    with tempfile.TemporaryDirectory() as td:
        proj = os.path.join(td, "app")
        shutil.copytree(os.path.join(ROOT, "template"), proj)
        with open(os.path.join(proj, "leak.java"), "w") as f:
            f.write('String k = "AIza' + "A" * 35 + '";\n')
        r = run(os.path.join(ROOT, "scripts/check.py"), proj)
        if r.returncode == 0 or "API key" not in r.stdout:
            failures.append(f"planted secret should fail checker:\n{r.stdout}")
    # 3. Rename changes name + package and still passes
    with tempfile.TemporaryDirectory() as td:
        proj = os.path.join(td, "app")
        shutil.copytree(os.path.join(ROOT, "template"), proj)
        r = run(os.path.join(ROOT, "scripts/rename.py"), proj,
                "--name", "My App", "--package", "com.you.myapp", "--yes")
        if r.returncode != 0:
            failures.append(f"rename failed:\n{r.stdout}{r.stderr}")
        r = run(os.path.join(ROOT, "scripts/check.py"), proj)
        if r.returncode != 0:
            failures.append(f"renamed project should pass checker:\n{r.stdout}")
        if not os.path.isfile(os.path.join(
                proj, "app/src/main/java/com/you/myapp/MainActivity.java")):
            failures.append("renamed Java folder missing")
    # 4. Skill copies are in sync
    for copy in (".agents/skills/phone-apk-build/SKILL.md",
                 ".claude/skills/phone-apk-build/SKILL.md"):
        a = open(os.path.join(ROOT, "skills/phone-apk-build/SKILL.md")).read()
        b = open(os.path.join(ROOT, copy)).read()
        if a != b:
            failures.append(f"{copy} is out of sync; run scripts/sync_skills.py")
    if failures:
        print("FAIL")
        for f in failures:
            print("-", f)
        return 1
    print("All PhoneDev tests PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
