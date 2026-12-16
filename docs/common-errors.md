# Common errors — and the fix

Every error here was really hit while building apps from a phone.

## "Resource not accessible by integration" (403) on workflow file
Some GitHub integrations are not allowed to push files inside
`.github/workflows/`. Fix: add that one file yourself through the
GitHub website (Add file → Create new file → type the full path).
Your other files push normally.

## New APK will not install over the old app
Two usual causes:
1. `versionCode` was not increased. Bump it by 1 in `app/build.gradle`.
2. The signing key changed. Android only accepts updates signed with the
   same key as the first install. Keep one key for the life of the app.

## "Resource linking failed" / AAPT error
Look at the **first** error line, ignore the rest. Usual causes: a stray
file with no extension inside `res/`, a theme whose parent does not
exist, or a typo in a resource name. Delete stray files first.

## Build is green but the phone still shows the old app
You probably installed an old artifact. Check the version shown inside
the app, and download the artifact from the newest Actions run.

## GitHub upload did not replace my file
Web upload replaces only at the **exact same path**, and takes at most
100 files at a time. `app/build.gradle` and `build.gradle` are different
files. When in doubt, open the file on GitHub and read what is really there.

## App stops working when the screen is off
Many phones (Vivo, Oppo, Xiaomi) kill background apps aggressively.
Set battery to **Unrestricted** and **Auto-start ON** for your app.
Some phones still kill it — tell your users honestly.

## I pushed an API key to a public repo
Treat the key as leaked forever, even after deleting the file.
1. Revoke/rotate the key at the provider first.
2. Remove it from code; put the new key in app Settings or GitHub Secrets.
3. Run `scripts/check.py` before the next push — it scans for this.

## "SDK location not found" / Gradle errors on GitHub Actions
The PhoneDev workflow installs Java and Gradle itself; do not add a
`local.properties` file (it points to a PC path that does not exist on
GitHub). If you changed the workflow, compare it with the template copy.
