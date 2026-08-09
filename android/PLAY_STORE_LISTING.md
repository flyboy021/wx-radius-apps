# Vicinity — Google Play listing (copy/paste)

Everything below is ready to paste into the Play Console. Fields have character
limits noted; the drafts fit inside them.

---

## App details

- **App name** (max 30): `Vicinity`
- **Category / Primary**: Weather
- **Contact email**: dehaven.jeremy@gmail.com
- **Privacy policy URL**: `https://flyboy021.github.io/Wx-radius/privacy.html`  ← use this (the live page, NOT the github.com/blob link)
- **Website** (optional): `https://flyboy021.github.io/Wx-radius/`
- **Contains ads**: No
- **In‑app purchases**: No (the “Tip the dev” button opens an external Buy Me a Coffee page in the browser)

---

## Short description (max 80 characters)

```
METARs, TAFs & radar in plain English — for pilots and student pilots.
```

## Full description (max 4000 characters)

```
Vicinity is a fast, no-clutter aviation weather app for pilots — and for student pilots still learning to read the code. Open it and instantly see the latest METARs and TAFs for reporting stations around you, color-coded by flight category (VFR, MVFR, IFR, LIFR) on a clean, full-screen map.

Built for quick situational awareness before and during flight.

NEW TO AVIATION WEATHER?
Vicinity is a great way to learn. Read any report in plain English instead of raw code, and tap to switch knots to mph and °C to °F while you get comfortable with the format. When you're ready, flip back to raw METAR/TAF — the same report, your choice.

WHAT YOU GET
• Nearby weather at a glance — every reporting station within 25, 50, or 100 nm, or a whole-region overview, plotted and color-coded by flight category.
• Route weather — enter your route (e.g. KDFW KOKC KICT) or tap airports on the map, pick a corridor width, and see conditions listed in order from departure to destination, with the worst category and nearest IFR field called out.
• Plain-English decoding — tap any station for a fully decoded METAR: wind (with a wind barb), visibility, sky, temperature/dewpoint, relative humidity, altimeter, and density altitude. Comprehensive remarks decoding, too.
• TAFs with a timeline — each forecast period color-coded by category, with a NOW marker showing where you are in the forecast.
• Animated weather radar overlay.
• Digital ATIS where available.
• One-tap toggles — raw ↔ plain English, knots ↔ mph, °C ↔ °F, and Zulu ↔ local time. Learner-friendly, but out of the way when you don't need it.
• Works great installed to your home screen and runs full-screen.

DATA
Weather comes from the FAA's Aviation Weather Center. Radar from RainViewer. Maps from CARTO.

No accounts. No ads. No trackers. Free.

IMPORTANT
Vicinity provides weather information for situational awareness only. It is NOT an official weather briefing. Always obtain an official briefing from an approved source before flight.
```

---

## What's new / release notes (max 500 characters)

```
Welcome to Vicinity 1.0!

See the latest METARs, TAFs, ATIS and live radar for airports near you or all along your route — color-coded VFR to LIFR on a full-screen map.

New to aviation weather? Read every report in plain English, and tap to switch knots/mph and °C/°F while you learn.

Fast, free, no accounts, no ads. Feedback welcome — fly safe!
```

---

## Graphics assets you need to upload

| Asset | Size | Notes |
|------|------|------|
| App icon | 512 × 512 PNG | you have `icon-512.png` |
| Feature graphic | 1024 × 500 PNG/JPG | required; a simple banner with the map + “Vicinity” |
| Phone screenshots | min 2 (up to 8), 16:9 or 9:16 | map view, an open station popup, the route view, a TAF with the NOW marker |

(If you want, I can generate the feature graphic and help you capture/crop screenshots.)

---

## Data safety form (answers)

**Does your app collect or share any of the required user data types?** → **Yes**

Add ONE data type:

- **Category: Location → Precise location**
  - Collected: **Yes**
  - Shared: **No**
  - Processed ephemerally: **Yes** (used to build the map area, not stored)
  - Required or optional: **Optional** (users can decline and search by airport identifier)
  - Purpose: **App functionality**

Do **not** add any other data types (no name, email, contacts, photos, financial info, identifiers, etc. — the app collects none).

Other questions:
- **Is all user data encrypted in transit?** → **Yes** (all requests are HTTPS)
- **Do you provide a way for users to request data deletion?** → **No** (nothing is stored to delete)
- **Does your app use an advertising ID?** → **No**

> Note on location: the app uses your device location only to center the weather
> search; the resulting map coordinates are sent to the FAA weather service to
> fetch nearby weather. Nothing is stored or associated with you. Optional —
> location can be declined and airports searched by identifier.

---

## Content rating questionnaire

- App category: **Utility / Productivity / Communication → Reference/Weather** (choose Utility if Weather isn’t offered in the questionnaire).
- Answer **No** to all questions about violence, sexual content, profanity, drugs, gambling, etc.
- Expected result: **Everyone / PEGI 3.**

## Target audience & content

- Target age group: **18+ / not directed at children** (it’s a tool for pilots).
- Does the app appeal to children? **No.**

## App access

- If the reviewer needs to test with no special login: choose **“All functionality is available without special access.”** (No account needed. GPS can be declined and an airport typed instead.)

---

## Release checklist

1. Create the app in Play Console (name: Vicinity, free, Weather).
2. Build a **signed AAB** in Android Studio (Build → Generate Signed Bundle) — back up the keystore.
3. Fill in this listing (store presence), Data safety, content rating, target audience.
4. Upload the AAB to **Production** (or Internal testing first, recommended).
5. Add the privacy policy URL.
6. Submit for review.
```
