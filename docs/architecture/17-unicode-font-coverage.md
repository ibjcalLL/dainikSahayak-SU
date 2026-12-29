# Unicode font coverage

The web client requests Google Fonts Noto families for Latin, Bengali, Devanagari, Gujarati, Gurmukhi, Odia, Tamil, Telugu, Kannada, Malayalam, Sinhala, Meetei Mayek, Ol Chiki, Arabic, Urdu Nastaliq and Symbols 2. Google Fonts serves browser-optimized WOFF2 assets. Script-specific CSS stacks fall back to installed platform fonts, including Android's Noto families, when offline.

The app root receives a language tag from the selected UI language. The script-specific selectors allow the browser to choose appropriate glyph designs and shaping engines. No single font covers every Unicode script.

This change does not bundle TTF/OTF files into the APK. Android uses platform-installed fonts offline; web uses Google Fonts WOFF2 online and local system fallbacks offline. If deterministic bundled TTF/OTF coverage is required, the exact static font assets must be selected, licensed, packaged and checked against APK size and target-device shaping.

The source contract test verifies configured families and fallback selectors. It does not replace visual QA for conjuncts, combining marks, bidirectional text, line breaking, or missing glyphs.
