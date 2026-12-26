# FBUD Universal Indic Rendering Engine — Adoption Assessment

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Input reviewed: `FBUD_Universal_Indic_Rendering_Engine_v1.0.zip`
- Assessment date: 2026-12-26
- Decision: Adopt as an optional desktop/CI text-quality diagnostic candidate; do not embed its Python/Qt runtime in the Android or browser application.
- Evidence status: Source archive inspected; target-app integration and cross-device rendering not tested.

## 1. Executive decision

The FBUD package is relevant to Dainik Sahayak because the app must display Bengali, Hindi and other Indic scripts correctly across web and Android surfaces. Its useful contributions are Unicode NFC normalization, grapheme-cluster inspection, Unicode-block diagnostics, font cmap auditing, HarfBuzz glyph-shaping diagnostics, and a Qt-based desktop PNG rendering path.

However, the supplied implementation is a Python desktop/library package. It depends on PySide6, uharfbuzz, fontTools and regex. Its README explicitly says it is not an Android SDK and recommends a separate Android integration using Android's native text stack or native HarfBuzz integration. It must therefore not be added to the React/Capacitor production runtime or APK as-is.

**Adoption boundary:** retain the package as an optional engineering/QA tool after its defects, dependencies, licensing/provenance and test corpus are reviewed. For the actual app, use Unicode logical-order text and the platform's native browser/Android shaping stack with tested fonts and CSS/font fallback. Do not manually reorder Indic characters or matras.

## 2. Useful capabilities found in the archive

| Capability | App relevance | Proposed use |
|---|---|---|
| NFC normalization | Reduces inconsistent Unicode representations | Normalize user-entered/display text at safe data boundaries; never use compatibility normalization (NFKC/NFKD) indiscriminately |
| Grapheme segmentation using regex `\\X` | Useful for cursor, selection and test diagnostics | QA/test tooling; UI editing should use platform grapheme-aware APIs |
| Unicode block detection | Can identify broad script blocks | Diagnostics only; not a reliable language detector |
| Font cmap coverage audit | Helps detect missing glyph coverage | Optional font QA before bundling or selecting fonts |
| HarfBuzz shaping diagnostics | Exposes glyph IDs, clusters, advances and offsets | Compare script/font shaping in a controlled engineering environment |
| Qt image rendering | Allows reproducible desktop sample images | Optional visual reference generation, not app rendering |
| Whole-grapheme font fallback | Avoids splitting a grapheme across fonts in its Qt path | Design principle for QA; must validate actual Android/browser fallback separately |

## 3. Compatibility and defects to resolve before using the package

1. **Python desktop dependencies:** PySide6, uharfbuzz, fontTools and regex add a large toolchain and are not appropriate dependencies for the React/Capacitor application bundle.
2. **Android mismatch:** Qt's desktop rendering path is not the Android application text renderer. A successful Qt image does not prove Chrome, Firefox, Safari, Edge or Android System WebView output.
3. **Package import defect observed:** `fbud/__init__.py` imports `FontInfo` from `fbud.engine`, while the inspected engine source imports `FontManager` from `fbud.fonts` and does not define or import `FontInfo`. The public package import is therefore expected to fail unless corrected.
4. **Headless Qt considerations:** the engine creates a QApplication when needed; CI rendering needs a supported Qt platform plugin/headless configuration and must be tested explicitly.
5. **Font licensing/provenance:** the archive does not include a clearly identified font asset bundle or a license file for the engine itself. Review provenance, copyright and redistribution rights before copying code or fonts into the repository or APK.
6. **Coverage is not correctness:** cmap coverage or the presence of GSUB/GPOS tables does not prove correct shaping. The supplied README correctly calls for script-specific corpus and visual regression tests.
7. **Unicode block detection is limited:** it is broad block detection, not full Unicode Script-property or language detection.
8. **Bidirectional and advanced text features:** the README lists bidi editing, TTC collections, variable-font axes and other capabilities as future extensions.

## 4. Recommended Dainik Sahayak implementation

### Runtime (web and Android)
- Keep text in Unicode logical order.
- Use NFC normalization where appropriate; preserve original user data where exact byte/code-point fidelity is required.
- Use platform-native shaping: browser text layout and Android native text/WebView stack.
- Define a reviewed font stack with script coverage and sensible fallbacks; bundle only fonts whose licenses permit redistribution.
- Avoid splitting a grapheme cluster across fallback fonts where the rendering platform permits control.
- Do not infer a user's language solely from Unicode block detection.
- Do not manually reorder consonants, vowel signs, viramas, ZWJ or ZWNJ.

### QA and engineering tooling
- Add a multilingual rendering corpus for Bengali, Devanagari/Hindi, Gurmukhi, Gujarati, Odia, Tamil, Telugu, Kannada and Malayalam, prioritising the actual supported product languages first.
- Include conjuncts, reph, rakar, pre-base matras, dependent vowel signs, nukta, ZWJ/ZWNJ, punctuation, numerals, mixed Latin/Indic text, emoji and line wrapping.
- Use FBUD only as an optional desktop diagnostic after fixing its import defect and establishing dependency and license approval.
- Compare reference output with actual browser and Android device screenshots; Qt output is one diagnostic reference, not the acceptance oracle.
- Run tests on the project's declared browsers and the physical Android test device.
- Record font file/version/hash, OS, browser/WebView version, device, expected output and actual output for every visual regression.

## 5. Acceptance gates before adoption

| Gate | Required evidence | Status |
|---|---|---|
| Source and license review | Clear authorship, license and redistribution decision | Pending |
| Package import correction | Clean import and unit tests in a supported Python environment | Failed by static inspection; correction pending |
| Dependency review | Pinned, audited tool dependencies and reproducible optional setup | Pending |
| Indic corpus | Reviewed expected strings and reference images | Pending |
| Browser verification | Real rendering checks in Chrome, Safari, Firefox and Edge | Pending |
| Android verification | Real device/WebView rendering checks on Android 12+ | Pending |
| Accessibility and editing | Cursor movement, selection, copy/paste, screen reader and line-wrap checks | Pending |
| Performance | Startup, memory and large-text rendering measurements | Pending |

## 6. Current scope and security boundary

This assessment does not add the Python engine to the app, does not add fonts to the APK, and does not claim any rendering defect has been fixed. The current prototype remains a synthetic-data demo. No user data is sent to the supplied engine. Any future desktop QA runner should process test strings only and must not log personal content.

## 7. Final recommendation

**Use the FBUD concepts and, conditionally, its diagnostic tool; do not integrate its Python/Qt runtime into the Android/browser app.** The most valuable immediate action is to create and execute a real Indic script rendering test corpus against the app's actual browser and Android rendering stack. This provides evidence relevant to the delivered product rather than assuming desktop Qt output transfers to Android.
