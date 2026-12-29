# Unicode font coverage

The web client bundles 15 TrueType Noto fonts under `apps/web/public/fonts`: Bengali, Devanagari, Gujarati, Gurmukhi, Odia, Tamil, Telugu, Kannada, Malayalam, Sinhala, Meetei Mayek, Ol Chiki, Arabic, Urdu Nastaliq and Symbols 2. Each family directory contains its upstream SIL Open Font License 1.1 notice. Font files are served locally by the web app and packaged into the Capacitor web assets, so these script fonts do not require a network connection or Google Fonts availability.

Google Fonts supplies optional WOFF2 fallback families for Latin and other unbundled characters. CSS uses local script-specific TTFs first, then Google Fonts, then installed platform fonts. The app root receives a language tag from the selected UI language. No single font covers every Unicode script; script-specific families and platform shaping are required.

The bundled TTF files add approximately 8.75 MiB before compression to web assets/APK. Validate final APK size and test actual shaping on supported Android versions. The automated source contract verifies the TTF assets, per-family licenses, CSS registration and language selectors. It does not replace visual QA for conjuncts, combining marks, bidirectional text, line breaking, or missing glyphs.

All bundled assets are TTF; no OTF files are currently bundled. Google Fonts WOFF2 is retained as a secondary online fallback.
