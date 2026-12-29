# Unicode font coverage

The web client bundles 15 TrueType Noto fonts for Bengali, Devanagari, Gujarati, Gurmukhi, Odia, Tamil, Telugu, Kannada, Malayalam, Sinhala, Meetei Mayek, Ol Chiki, Arabic, Urdu Nastaliq and Unicode Symbols 2. Every font family directory includes its upstream SIL Open Font License 1.1 notice. The app can render these fonts without a network connection. Google Fonts provides an optional online Noto Sans fallback for Latin and other characters.

The fonts are registered through script-specific @font-face declarations and language selectors. The system shaping engine remains responsible for conjuncts, combining marks and bidirectional layout. Automated tests verify the bundled assets, license notices and CSS registration; visual device QA remains required.
