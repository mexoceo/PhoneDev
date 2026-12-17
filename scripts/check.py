#!/usr/bin/env python3
"""PhoneDev pre-build checker.

Usage: python3 scripts/check.py <project-dir>
Plain-English report. Exit code 0 = ready, 1 = fix the errors first.
"""
import os, re, sys

SECRET_PATTERNS = [
    (r"AIza[0-9A-Za-z_\-]{35}", "Google API key"),
    (r"sk-[A-Za-z0-9]{20,}", "OpenAI-style API key"),
    (r"ghp_[A-Za-z0-9]{30,}", "GitHub token"),
    (r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b", "Telegram bot token"),
    (r"(?i)(password|passwd|secret)\s*=\s*[\"\'][^\"\']{4,}[\"\']", "hard-coded password/secret"),
]
SKIP_DIRS = {".git", "build", ".gradle", "__pycache__"}
TEXT_EXT = {".java", ".kt", ".xml", ".gradle", ".properties", ".md", ".yml", ".yaml", ".json", ".txt", ".py"}

def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    if root in ("-h", "--help"):
        print(__doc__)
        return 0
    if not os.path.isdir(root):
        print(f"ERROR: folder not found: {root}")
        return 1
    errors, warnings, ok = [], [], []

    # 1. Secret scan
    found_secret = False
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if os.path.splitext(fn)[1] not in TEXT_EXT and fn not in {".env", "key.properties"}:
                continue
            path = os.path.join(dirpath, fn)
            try:
                text = open(path, encoding="utf-8", errors="ignore").read()
            except OSError:
                continue
            for pattern, label in SECRET_PATTERNS:
                if re.search(pattern, text):
                    rel = os.path.relpath(path, root)
                    errors.append(f"Possible {label} inside {rel}. "
                                  "Move it to app Settings or GitHub Secrets. "
                                  "If this repo is public, rotate the key now.")
                    found_secret = True
    if not found_secret:
        ok.append("No secrets found in code.")

    # 2. Android project checks (only if this looks like an app project)
    gradle = os.path.join(root, "app", "build.gradle")
    manifest = os.path.join(root, "app", "src", "main", "AndroidManifest.xml")
    if os.path.isfile(gradle):
        g = open(gradle, encoding="utf-8", errors="ignore").read()
        m_code = re.search(r"versionCode\s+(\d+)", g)
        m_name = re.search(r'versionName\s+"([^"]+)"', g)
        m_pkg = re.search(r'applicationId\s+"([^"]+)"', g)
        if m_code and m_name:
            ok.append(f"Version found: versionCode {m_code.group(1)}, versionName {m_name.group(1)}. "
                      "Bump versionCode before every release.")
        else:
            errors.append("app/build.gradle is missing versionCode or versionName.")
        if m_pkg and m_pkg.group(1).startswith("com.example"):
            warnings.append(f"Package is still {m_pkg.group(1)}. Rename it before your first "
                            "release (see docs/rename-your-app.md).")
        if os.path.isfile(manifest):
            man = open(manifest, encoding="utf-8", errors="ignore").read()
            if "android.permission.INTERNET" in man:
                ok.append("INTERNET permission declared.")
            if m_pkg:
                pkg_path = os.path.join(root, "app", "src", "main", "java",
                                        *m_pkg.group(1).split("."))
                if os.path.isdir(pkg_path):
                    ok.append("Java folder matches the package name.")
                else:
                    errors.append(f"Java folder for package {m_pkg.group(1)} not found at "
                                  f"{os.path.relpath(pkg_path, root)}. Package and folder must match.")
        else:
            errors.append("AndroidManifest.xml not found at app/src/main/.")
        # stray files in res/
        res = os.path.join(root, "app", "src", "main", "res")
        if os.path.isdir(res):
            for dirpath, _, filenames in os.walk(res):
                for fn in filenames:
                    if "." not in fn:
                        errors.append(f"Stray file with no extension in res/: "
                                      f"{os.path.relpath(os.path.join(dirpath, fn), root)}. "
                                      "This breaks resource linking. Delete it.")
        # workflow present?
        wf = os.path.join(root, ".github", "workflows", "build-apk.yml")
        wf_alt = os.path.join(root, "github-workflows", "build-apk.yml")
        if os.path.isfile(wf):
            ok.append("APK build workflow is in place (.github/workflows/build-apk.yml).")
        elif os.path.isfile(wf_alt):
            warnings.append("Workflow is still in github-workflows/. Move it to "
                            ".github/workflows/build-apk.yml in YOUR repo to switch on builds.")
        else:
            warnings.append("No build-apk.yml workflow found. Pushes will not build an APK.")
        if os.path.isfile(os.path.join(root, "local.properties")):
            errors.append("local.properties found. It points to a PC path and breaks "
                          "GitHub Actions builds. Delete it.")
    else:
        warnings.append("No app/build.gradle here, so Android checks were skipped. "
                        "Point the checker at your app project folder.")

    print("PhoneDev checker report")
    print("=" * 40)
    for line in ok:
        print(f"  OK    {line}")
    for line in warnings:
        print(f"  WARN  {line}")
    for line in errors:
        print(f"  ERROR {line}")
    print("=" * 40)
    if errors:
        print(f"Result: {len(errors)} error(s) to fix before you push.")
        return 1
    print("Result: ready to push." + (f" ({len(warnings)} warning(s) to read.)" if warnings else ""))
    return 0

if __name__ == "__main__":
    sys.exit(main())
