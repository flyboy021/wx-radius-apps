# Wx-radius repository layout

This is a local, organized copy prepared for a future GitHub repository. It has not been published or connected to GitHub.

## Folders

- `web/` contains the standalone website and PWA files.
- `ios/` contains the working Xcode project, its bundled web files, and the Capacitor setup used for the iPhone app.
- `android/` contains the existing Android project, its bundled web files, and Play Store materials.

The iOS and Android projects each currently carry their own copy of the web files. Keep them that way until a shared-build setup is deliberately chosen. They currently use different Capacitor versions, so they should not be combined automatically.

## Before creating the new GitHub repository

1. Decide whether this will be one repository for all three apps, or whether Android stays in its own repository.
2. Decide which web copy should become the single shared source for future updates. The `web/` folder is the natural candidate, but the native projects will need a tested sync process after that change.
3. Review the included store screenshots and project files before publishing. No build outputs or local dependency folders are included.

