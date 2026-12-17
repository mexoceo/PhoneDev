#!/usr/bin/env python3
"""PhoneDev Doctor Report: score a project folder out of 100.

Usage: python3 scripts/doctor.py <project-dir>

Works on two kinds of folders:
- an app project (has app/build.gradle), e.g. your copy of template/
- the PhoneDev kit repo itself (no app/build.gradle)

Plain-English report with a fix suggestion for every point lost.
Exit code 0 = score 50 or more, 1 = below 50 (fix the big things first).
"""
import os, re, sys

SECRET_PATTERNS = [
    (r"AIza[0-9A-Za-z_\-]{35}", "Google API key"),
    (r"sk-[A-Za-z0-9]{20,}", "OpenAI-style API key"),
    (r"ghp_[A-Za-z0-9]{30,}", "GitHub token"),
    (r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b", "Telegram bot token"),
]
SKIP_DIRS = {".git", "build", ".gradle", "__pycache__"}
TEXT_EXT = {".java", ".kt", ".xml", ".gradle", ".properties", ".md",
            ".yml", ".yaml", ".json", ".txt", ".py"}
ALWAYS_SCAN = {".env", "key.properties", "local.properties"}


def read(path):
    try:
        return open(path, encoding="utf-8", errors="ignore").read()
    except OSError:
        return ""


def find_secrets(root):
    hits = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if os.path.splitext(fn)[1] not in TEXT_EXT and fn not in ALWAYS_SCAN:
                continue
            text = read(os.path.join(dirpath, fn))
            for pattern, label in SECRET_PATTERNS:
                if re.search(pattern, text):
                    hits.append(f"{label} in {os.path.relpath(os.path.join(dirpath, fn), root)}")
    return hits


class Report:
    def __init__(self):
        self.score = 0
        self.lines = []

    def check(self, points, ok, good, fix):
        if ok:
            self.score += points
            self.lines.append(f"  +{points:<3} {good}")
        else:
            self.lines.append(f"  +0   MISSING ({points} pts): {fix}")

    def partial(self, got, points, good, fix):
        self.score += got
        if got == points:
            self.lines.append(f"  +{points:<3} {good}")
        else:
            self.lines.append(f"  +{got:<3} PARTIAL ({points} pts): {fix}")


def doctor_app(root, r):
    gradle = read(os.path.join(root, "app", "build.gradle"))
    manifest = read(os.path.join(root, "app", "src", "main", "AndroidManifest.xml"))
    readme = read(os.path.join(root, "README.md"))

    r.check(10, len(readme) > 200,
            "README explains the app",
            "Add a README.md that says what your app does and how to install it.")
    r.check(10, os.path.isfile(os.path.join(root, "LICENSE")),
            "LICENSE file present",
            "Add a LICENSE file (MIT is fine) so people know they may use your code.")
    if os.path.isfile(os.path.join(root, ".github", "workflows", "build-apk.yml")):
        r.partial(15, 15, "APK build workflow switched on (.github/workflows/build-apk.yml)", "")
    elif os.path.isfile(os.path.join(root, "github-workflows", "build-apk.yml")):
        r.partial(8, 15, "",
                  "Workflow exists but is not switched on. Move github-workflows/build-apk.yml "
                  "to .github/workflows/build-apk.yml in your repo.")
    else:
        r.partial(0, 15, "",
                  "No build-apk.yml workflow. Without it, pushes will not build an APK.")
    secrets = find_secrets(root)
    r.check(20, not secrets,
            "No secrets found in code",
            "Secret found: " + "; ".join(secrets) +
            ". Move it to app Settings or GitHub Secrets and rotate the key.")
    r.check(10, bool(re.search(r"versionCode\s+\d+", gradle)) and
            bool(re.search(r'versionName\s+"[^"]+"', gradle)),
            "versionCode and versionName set",
            "Set versionCode and versionName in app/build.gradle. "
            "Bump versionCode by 1 before every release.")
    icon = ('android:icon' in manifest and
            os.path.isdir(os.path.join(root, "app", "src", "main", "res")) and
            any("ic_launcher" in fn
                for _, _, fns in os.walk(os.path.join(root, "app", "src", "main", "res"))
                for fn in fns))
    r.check(10, icon,
            "App icon set",
            "Add a launcher icon (res/mipmap-anydpi-v26/ic_launcher.xml) and "
            "android:icon in AndroidManifest.xml. Default icons look unfinished.")
    m_pkg = re.search(r'applicationId\s+"([^"]+)"', gradle)
    r.check(10, bool(m_pkg) and not m_pkg.group(1).startswith("com.example"),
            "Package name is your own",
            "Package is still com.example.* — rename it before your first release "
            "(scripts/rename.py does name + package together).")
    gitignore = read(os.path.join(root, ".gitignore"))
    r.check(5, "*.keystore" in gitignore or "*.jks" in gitignore,
            ".gitignore protects signing keys",
            "Add a .gitignore with *.keystore, *.jks, *.apk and local.properties "
            "so secrets and build junk never get committed.")
    signing = ("signing" in readme.lower() or "keystore" in readme.lower() or
               os.path.isfile(os.path.join(root, ".github", "workflows", "release.yml")) or
               os.path.isfile(os.path.join(root, "github-workflows", "release.yml")))
    r.check(5, signing,
            "Release/signing path exists",
            "Add the release workflow and note your signing plan: one key for the "
            "life of the app, stored in GitHub Secrets, never in code.")
    r.check(5, 'android:exported="true"' in manifest and "android:label" in manifest,
            "Manifest has label and exported launcher activity",
            "AndroidManifest.xml needs android:label and android:exported=\"true\" "
            "on the launcher activity, or the app will not install/launch cleanly.")


def doctor_kit(root, r):
    readme = read(os.path.join(root, "README.md"))
    r.check(15, len(readme) > 500,
            "README explains the kit",
            "Grow README.md: who it is for, quick start, what is inside.")
    r.check(10, os.path.isfile(os.path.join(root, "LICENSE")),
            "LICENSE file present", "Add a LICENSE file (MIT).")
    r.check(15, os.path.isfile(os.path.join(root, "template", "app", "build.gradle")) and
            os.path.isfile(os.path.join(root, "template", "github-workflows", "build-apk.yml")),
            "Template app + build workflow present",
            "template/ must contain the app and github-workflows/build-apk.yml.")
    secrets = find_secrets(root)
    r.check(20, not secrets,
            "No secrets found in code",
            "Secret found: " + "; ".join(secrets) + ". Remove and rotate it.")
    r.check(10, os.path.isfile(os.path.join(root, "scripts", "check.py")) and
            os.path.isfile(os.path.join(root, "scripts", "doctor.py")),
            "Checker and doctor scripts present",
            "scripts/check.py and scripts/doctor.py should both ship.")
    r.check(10, os.path.isdir(os.path.join(root, "tests")) and
            any(fn.startswith("test_") for fn in os.listdir(os.path.join(root, "tests"))),
            "Tests present",
            "Add tests/ so changes are proven, not promised.")
    r.check(10, os.path.isfile(os.path.join(root, "docs", "getting-started.md")) and
            os.path.isfile(os.path.join(root, "docs", "common-errors.md")),
            "Guides present (getting started + common errors)",
            "docs/getting-started.md and docs/common-errors.md are the phone user's lifeline.")
    r.check(5, os.path.isfile(os.path.join(root, "CONTRIBUTING.md")),
            "CONTRIBUTING.md present", "Add CONTRIBUTING.md so helpers know the rules.")
    r.check(5, os.path.isfile(os.path.join(root, "CHANGELOG.md")),
            "CHANGELOG.md present", "Add CHANGELOG.md and date every entry.")


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    if root in ("-h", "--help"):
        print(__doc__)
        return 0
    if not os.path.isdir(root):
        print(f"ERROR: folder not found: {root}")
        return 1
    r = Report()
    is_app = os.path.isfile(os.path.join(root, "app", "build.gradle"))
    print(f"PhoneDev Doctor Report — {'app project' if is_app else 'kit repo'}: {root}")
    print("=" * 56)
    (doctor_app if is_app else doctor_kit)(root, r)
    for line in r.lines:
        print(line)
    print("=" * 56)
    verdict = ("healthy" if r.score >= 85 else
               "usable, fix the gaps above" if r.score >= 50 else
               "needs work before you share it")
    print(f"Score: {r.score}/100 — {verdict}.")
    return 0 if r.score >= 50 else 1


if __name__ == "__main__":
    sys.exit(main())
