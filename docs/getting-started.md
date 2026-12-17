# Getting started — your first APK from a phone

You need: a phone, internet, a free GitHub account. Nothing else.

## Step 1 — Make your repository
1. Open github.com in your phone browser and sign in.
2. Tap **+** (top right) → **New repository**.
3. Name it after your app, keep it **Public**, tap **Create repository**.

## Step 2 — Copy the template
1. In the PhoneDev repo, open the `template/` folder.
2. Copy every file inside `template/` into your new repository, keeping
   the same folder structure (`app/`, `gradle` files, and so on).
   Tip: GitHub web upload takes up to 100 files at once and replaces a
   file only when the path matches exactly.

## Step 3 — Switch on the APK builder
1. In your repo, create the folder `.github/workflows/`.
2. Move `github-workflows/build-apk.yml` into it, so its full path is
   `.github/workflows/build-apk.yml`.
3. Commit. This one move is what turns on automatic APK builds.
   (It ships outside `.github/` so PhoneDev itself does not build your
   app — only your repo should.)

## Step 4 — Watch it build
1. Open the **Actions** tab in your repo.
2. A run named **Build APK** starts. Green tick = success.
3. Red cross = open the run, read the first error line, then check
   [common-errors.md](common-errors.md).

## Step 5 — Install your app
1. Open the finished run and download the **app-debug** artifact (a zip).
2. Extract it, tap the APK inside, allow install if Android asks.
3. Your app is on your phone. You built it without a PC.

## Step 6 — Make it yours
- Change the app name: `app/src/main/res/values/strings.xml`
- Change what the app does: `app/src/main/java/com/example/phonedev/MainActivity.java`
- Rename name + package together: see [rename-your-app.md](rename-your-app.md)
- Before every push, if you can run Python (Termux or any AI agent),
  run the checker: `python3 scripts/check.py .`
- Want a health score? `python3 scripts/doctor.py .` scores your
  project out of 100 and names every fix.

## Releasing a version people can download
1. Bump the version: `python3 scripts/bump_version.py . --yes`
   (or edit `versionCode` and `versionName` in `app/build.gradle` by hand).
   `versionCode` must go up by at least 1, every release.
2. Move `github-workflows/release.yml` to `.github/workflows/release.yml` once.
3. Create a tag like `v1.0` (Releases → Draft a new release → choose tag).
4. The release workflow builds the APK and attaches it to the release page.
   Anyone can download and install it — it is debug-signed on purpose,
   because an unsigned APK will not install at all.
5. Honest limit: the debug signing key on GitHub's builder changes
   between runs, so a newer release may refuse to install over the old
   one (uninstall first, or set up your own signing key in GitHub
   Secrets before sharing widely — one key for the life of the app).
