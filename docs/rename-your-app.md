# Rename your app (name + package)

Renaming only the visible name is easy. Renaming the package
(`com.example.phonedev`) touches several files at once — do them together
or the build breaks.

## Easy way (script)
```bash
python3 scripts/rename.py template --name "My App" --package com.yourname.myapp
```
The script shows every change first and asks before writing.
Add `--yes` to apply without asking.

## Manual way
Change the package in all of these places:
1. `app/build.gradle` — `namespace` and `applicationId`
2. `app/src/main/AndroidManifest.xml` — activity class path if fully written
3. The Java folder path: `app/src/main/java/com/example/phonedev/`
   becomes `app/src/main/java/com/yourname/myapp/`
4. The `package` line at the top of `MainActivity.java`

Change the visible name in `app/src/main/res/values/strings.xml`
(`app_name`). Then run the checker:

```bash
python3 scripts/check.py template
```

Note: a new package means Android treats it as a **different app**.
Old installs will not update into it. Rename before your first release.
