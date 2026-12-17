#!/usr/bin/env python3
"""PhoneDev version bump helper.

Usage:
  python3 scripts/bump_version.py <project-dir> [--part patch|minor|major] [--yes]

Bumps versionCode by 1 (always — Android refuses updates without it)
and versionName by the chosen part (default: patch, 1.0 -> 1.0.1).
Without --yes it only shows the plan, like scripts/rename.py.
"""
import argparse, os, re, sys


def bump_name(name, part):
    nums = [int(n) for n in name.split(".") if n.isdigit()]
    while len(nums) < 3:
        nums.append(0)
    if part == "major":
        nums = [nums[0] + 1, 0, 0]
    elif part == "minor":
        nums = [nums[0], nums[1] + 1, 0]
    else:
        nums = [nums[0], nums[1], nums[2] + 1]
    return ".".join(str(n) for n in nums)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--part", choices=["patch", "minor", "major"], default="patch")
    ap.add_argument("--yes", action="store_true", help="Apply changes")
    a = ap.parse_args()
    gradle_path = os.path.join(a.project, "app", "build.gradle")
    if not os.path.isfile(gradle_path):
        print(f"ERROR: {gradle_path} not found. Point this at your app project folder.")
        return 1
    g = open(gradle_path, encoding="utf-8").read()
    m_code = re.search(r"versionCode\s+(\d+)", g)
    m_name = re.search(r'versionName\s+"([^"]+)"', g)
    if not m_code or not m_name:
        print("ERROR: versionCode or versionName missing in app/build.gradle.")
        return 1
    old_code, old_name = int(m_code.group(1)), m_name.group(1)
    new_code, new_name = old_code + 1, bump_name(old_name, a.part)
    print(f"versionCode {old_code} -> {new_code}")
    print(f'versionName "{old_name}" -> "{new_name}"')
    if not a.yes:
        print("Dry run only. Re-run with --yes to apply.")
        return 0
    g = re.sub(r"versionCode\s+\d+", f"versionCode {new_code}", g, count=1)
    g = re.sub(r'versionName\s+"[^"]+"', f'versionName "{new_name}"', g, count=1)
    open(gradle_path, "w", encoding="utf-8").write(g)
    print("Done. Now run: python3 scripts/check.py", a.project)
    return 0


if __name__ == "__main__":
    sys.exit(main())
