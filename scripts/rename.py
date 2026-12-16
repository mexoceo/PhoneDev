#!/usr/bin/env python3
"""PhoneDev rename helper: app name + package, together.

Usage:
  python3 scripts/rename.py <project-dir> --name "My App" --package com.you.myapp
  Add --yes to apply without asking. Without --yes it only shows the plan.
"""
import argparse, os, re, shutil, sys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--name", help='New visible app name, e.g. "My App"')
    ap.add_argument("--package", help="New package, e.g. com.yourname.myapp")
    ap.add_argument("--yes", action="store_true", help="Apply changes")
    a = ap.parse_args()
    root = a.project
    gradle = os.path.join(root, "app", "build.gradle")
    strings = os.path.join(root, "app", "src", "main", "res", "values", "strings.xml")
    if not os.path.isfile(gradle):
        print(f"ERROR: {gradle} not found. Point this at the template/app folder.")
        return 1
    g = open(gradle, encoding="utf-8").read()
    m = re.search(r'applicationId\s+"([^"]+)"', g)
    old_pkg = m.group(1) if m else None
    plan = []
    if a.name:
        plan.append(f'App name -> "{a.name}" in strings.xml')
    if a.package:
        if not re.fullmatch(r"[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+", a.package):
            print("ERROR: package must look like com.yourname.myapp (lowercase, dots).")
            return 1
        plan.append(f"Package {old_pkg} -> {a.package} in build.gradle, Java folder and package line")
    if not plan:
        print("Nothing to do. Pass --name and/or --package.")
        return 1
    print("Rename plan:")
    for p in plan:
        print(" -", p)
    if not a.yes:
        print("Dry run only. Re-run with --yes to apply.")
        return 0
    if a.name and os.path.isfile(strings):
        s = open(strings, encoding="utf-8").read()
        s = re.sub(r'(<string name="app_name">)[^<]*(</string>)',
                   lambda mm: mm.group(1) + a.name + mm.group(2), s)
        open(strings, "w", encoding="utf-8").write(s)
    if a.package and old_pkg and a.package != old_pkg:
        g = g.replace(old_pkg, a.package)
        open(gradle, "w", encoding="utf-8").write(g)
        old_dir = os.path.join(root, "app", "src", "main", "java", *old_pkg.split("."))
        new_dir = os.path.join(root, "app", "src", "main", "java", *a.package.split("."))
        if os.path.isdir(old_dir):
            os.makedirs(os.path.dirname(new_dir), exist_ok=True)
            shutil.move(old_dir, new_dir)
            for dirpath, _, filenames in os.walk(new_dir):
                for fn in filenames:
                    if fn.endswith((".java", ".kt")):
                        p = os.path.join(dirpath, fn)
                        t = open(p, encoding="utf-8").read()
                        t = t.replace(f"package {old_pkg}", f"package {a.package}")
                        open(p, "w", encoding="utf-8").write(t)
    print("Done. Now run: python3 scripts/check.py", root)
    return 0

if __name__ == "__main__":
    sys.exit(main())
