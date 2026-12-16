# Common errors (skill reference)

Short version. Full guide: `docs/common-errors.md` in the PhoneDev repo.

- **403 on workflow push** — integration lacks workflows permission.
  User adds `.github/workflows/build-apk.yml` via GitHub website once.
- **APK will not install over old app** — versionCode not bumped, or
  signing key changed. Bump versionCode; keep one key forever.
- **Resource linking failed** — stray file in `res/`, missing theme
  parent, or typo in a resource name. Check the first error line only.
- **Build green but old app on phone** — user installed an old artifact.
  Check versionName on the app screen before debugging code.
- **App killed in background** — phone battery manager. Unrestricted
  battery + Auto-start ON; some phones still kill, say so honestly.
- **Secret in public repo** — treat it as leaked forever. Revoke/rotate
  the key first, then remove it from code and history.
