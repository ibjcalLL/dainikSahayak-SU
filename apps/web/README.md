# Dainik Sahayak — Prototype Web Client

This directory contains the first lightweight, synthetic-data-only prototype shell for the Stable Version direction.

## Current functionality

- Responsive dashboard shell with a small task demonstration.
- English, Bengali, Banglish, Hindi and Hinglish display selection.
- Browser online/offline indicator.
- Accessible labels, keyboard-visible focus and touch-friendly controls.
- No authentication, backend calls, production data, external analytics or privileged device permissions.
- Demo task state is memory-only and resets on page reload.

## Candidate toolchain

- Node.js 24.x
- React / React DOM 19.3.1
- Vite 8.4.5 and @vitejs/plugin-react 6.4.0
- TypeScript 7.1.2
- Capacitor core / CLI / Android 9.2.1

Versions are pinned as a first implementation candidate, not yet proven as an integrated clean-checkout build. The lockfile must be generated and committed after dependency installation and review.

## Local commands

From this directory:

```bash
npm install
npm run typecheck
npm run build
npx cap add android
npx cap sync android
```

After Android platform generation, set and verify Android minSdk 31 or higher, inspect the generated manifest and Gradle files, then build a debug APK using the committed Gradle wrapper. The exact wrapper/AGP/JDK/SDK tuple must be validated rather than guessed.

## Build status

The source scaffold is committed but has not yet been installed, type-checked, built, wrapped into Android, installed on Redmi 13C 5G or tested in the selected browsers. No APK is available yet. Do not create the GitHub Actions APK workflow until a clean-checkout local debug build succeeds.
