#!/bin/bash
# Vicinity — re-apply the ProGuard fix after a fresh `npm install`.
#
# Why: the newer Android build tools (AGP) no longer accept the old default
# ProGuard file that Capacitor 6 references, which causes a build error:
#   `getDefaultProguardFile('proguard-android.txt')` is no longer supported...
# This points the Capacitor module files at the newer 'proguard-android-optimize.txt'.
#
# When to run: only if the ProGuard build error comes back (which happens after
# you run `npm install`). Normal rebuilds and `npx cap sync` do NOT need it.
#
# How to run, from the wx-radius-native folder:
#   bash fix-proguard.sh

cd "$(dirname "$0")" || exit 1

files=$(grep -rl "getDefaultProguardFile('proguard-android.txt')" node_modules/@capacitor 2>/dev/null)

if [ -z "$files" ]; then
  echo "Nothing to fix — no files reference the old ProGuard default. You're good."
  exit 0
fi

echo "$files" | while read -r f; do
  sed -i '' "s/proguard-android.txt/proguard-android-optimize.txt/g" "$f"
  echo "fixed: $f"
done

echo "Done. Reload the project in Android Studio (File > Reload All from Disk), sync, and rebuild."
