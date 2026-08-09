# Wx Radius — native apps (Capacitor)

This wraps your existing web app (in `www/`) into real **iOS** and **Android** apps for the
App Store and Google Play. Your web app is unchanged — Capacitor just packages it.

`www/` is a copy of your `wx-radius-web` app. When you update the web app, re-copy its
files into `www/` and run `npx cap sync` (see "Updating" below).

---

## What you need first
- **Node.js 18+** (you already have it).
- **Android:** Android Studio (free).
- **iOS:** a **Mac** with **Xcode** (free).
- Developer accounts when you're ready to publish: **Apple Developer $99/year**,
  **Google Play $25 one-time**.

## One-time setup
In Terminal, from this folder (`~/Desktop/wx-radius-native`):

```bash
npm install
npx cap add ios
npx cap add android
npx cap sync
```

This creates `ios/` and `android/` native project folders.

## Add the location permission (required — the app uses GPS)
- **iOS:** open `ios/App/App/Info.plist` and add:
  ```xml
  <key>NSLocationWhenInUseUsageDescription</key>
  <string>Wx Radius uses your location to show weather near you.</string>
  ```
- **Android:** open `android/app/src/main/AndroidManifest.xml` and add inside `<manifest>`:
  ```xml
  <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
  <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />
  ```

## Run it on a device / simulator
```bash
npx cap open ios        # opens Xcode → press Run
npx cap open android    # opens Android Studio → press Run
```

## App icon & name
- Name is already set to **Wx Radius** (in `capacitor.config.json`).
- For polished store icons, use a tool like **capacitor-assets**:
  ```bash
  npm install -D @capacitor/assets
  # put a 1024x1024 icon.png in this folder, then:
  npx capacitor-assets generate
  ```
  (Your `icon-512.png` is a starting point; stores want a 1024×1024.)

## Updating after you change the web app
```bash
# from ~/Desktop, copy the latest web files in:
cp wx-radius-web/index.html wx-radius-web/manifest.webmanifest \
   wx-radius-web/icon-192.png wx-radius-web/icon-512.png \
   wx-radius-native/www/
cd wx-radius-native && npx cap sync
```

## Publishing (when ready)
- **Android:** in Android Studio → Build → Generate Signed Bundle (AAB) → upload to the
  Google Play Console.
- **iOS:** in Xcode → Product → Archive → Distribute to App Store Connect.
- Each store needs: screenshots, a description, and a **privacy policy URL**
  (your app uses location + fetches public weather — a short privacy page is required).

## Notes
- The app talks to your Cloudflare Worker (`metarsfast…workers.dev`) for weather/ATIS and to
  RainViewer/CartoDB for tiles — all over HTTPS, which the native config already allows.
- The service worker (`sw.js`) is intentionally not bundled; the native shell doesn't need it.
