# Indic Language Rendering Test Corpus and Acceptance Plan

**Project:** Dainik Sahayak | Daily Helper — Supreme Ultra  
**Work package:** WP-08 — Prototype quality and build-readiness  
**Status:** Proposed test specification; limited Unicode-integrity smoke evidence recorded below; not an approved release gate.

## 1. Purpose and scope

This document defines a reusable test corpus and acceptance approach for multilingual Indic text rendering across the web prototype and the later Android application. It complements the FBUD Universal Indic Rendering Engine adoption assessment.

The corpus is intended to reveal shaping, normalization, fallback, line-layout, input, selection, accessibility, and mixed-script defects. It is not a certification of any font, rendering engine, browser, or device.

## 2. Script and language coverage

Initial priority coverage:

| Priority | Script / language | Sample text |
|---|---|---|
| P0 | Bengali | বাংলা ভাষায় দৈনন্দিন সহায়তা |
| P0 | Devanagari / Hindi | दैनिक सहायता और जानकारी |
| P0 | Latin / English | Daily Helper — settings, search, and help |
| P1 | Bengali + Latin | বাংলা text এবং English শব্দ |
| P1 | Devanagari + Latin | हिंदी text और English शब्द |
| P2 | Gujarati | ગુજરાતી ભાષા સહાય |
| P2 | Odia | ଓଡ଼ିଆ ଭାଷା ସହାୟତା |
| P2 | Gurmukhi / Punjabi | ਪੰਜਾਬੀ ਭਾਸ਼ਾ ਸਹਾਇਤਾ |
| P2 | Tamil | தமிழ் மொழி உதவி |
| P2 | Telugu | తెలుగు భాషా సహాయం |
| P2 | Kannada | ಕನ್ನಡ ಭಾಷಾ ಸಹಾಯ |
| P2 | Malayalam | മലയാളം ഭാഷാ സഹായം |
| P2 | Meetei Mayek | ꯃꯤꯇꯩꯂꯣꯟ |
| P2 | Ol Chiki / Santali | ᱥᱟᱱᱛᱟᱲᱤ |

P0 is the minimum prototype focus based on the currently selected product languages. P1 and P2 are extensibility coverage; do not claim support until the relevant fonts, input methods, shaping, accessibility, and device/browser checks have been completed. The sample strings are smoke-test fixtures, not linguistic validation.

## 3. Rendering test categories

### 3.1 Unicode and normalization
- Compare visually equivalent NFC and NFD fixtures where the script and sequence permit it.
- Check combining marks, dependent vowels, virama/halant sequences, conjuncts, reph and pre-base matra placement where applicable.
- Verify that rendering does not silently mutate the stored logical text.
- Until a product-wide text-storage policy is approved, use normalization for controlled comparisons only; do not destructively rewrite user-entered or imported content.

### 3.2 Shaping and fallback
- Check conjunct formation and mark placement using representative script-specific fixtures.
- Check fallback when the preferred font lacks a glyph.
- Confirm no tofu boxes, missing glyphs, detached marks, unexpected dotted circles, or overlapping glyphs.
- Record the exact OS, browser, app build, font family/version, and rendering environment for every result.
- Review font licensing before bundling any font. Do not add fonts solely because they appear on a developer workstation.

### 3.3 Layout and interaction
- Test short labels, long paragraphs, headings, buttons, cards, lists, form fields, notifications, and narrow-screen layouts.
- Test line wrapping, clipping, truncation, scrolling, dynamic text scaling, orientation changes, and low-width viewports.
- Test mixed Bengali/Hindi and Latin text, numerals, dates, punctuation, brackets, currency symbols, and emoji.
- Verify copy, paste, selection, search, and input-method composition preserve the intended logical Unicode sequence.
- Verify that font scaling does not hide controls or make essential actions unreachable.

### 3.4 Accessibility
- Check accessible names and screen-reader output for logical reading order.
- Check keyboard navigation, visible focus, zoom/text scaling, and sufficient contrast.
- Do not infer screen-reader correctness from visual screenshot review alone.

### 3.5 Offline and degraded conditions
- Verify essential text remains legible when offline and when remote font delivery is unavailable.
- Check that fallback behavior is deterministic and does not block the dashboard.
- Record which fonts are locally bundled versus platform-provided.

## 4. Target environment matrix

Run and record results separately; a browser passing on desktop does not establish a pass on Android.

| Environment | Required coverage |
|---|---|
| Android physical device | Redmi 13C 5G; Android 12+ target baseline; record actual OS version and build |
| Android browser | Chrome on the physical device |
| Desktop browsers | Chrome, Safari, Firefox, and Microsoft Edge |
| Android application | Generated Capacitor/native Android prototype after the project is buildable |
| Viewports | Narrow phone, standard phone, tablet, and desktop widths |

Safari coverage requires an available supported Apple environment. Do not report Safari as tested merely because the project runs in another browser.

## 5. Acceptance criteria

A fixture/environment pair passes only when all applicable checks below are satisfied:

1. **Glyph completeness:** no missing-glyph placeholders for the approved fixture and declared font environment.
2. **Shaping integrity:** combining marks and script-specific shaping appear attached and in the expected visual order, reviewed by a competent language reviewer for that script.
3. **Text integrity:** copy/paste and search preserve the logical Unicode sequence; no silent data loss or unexpected character substitution.
4. **Layout integrity:** no clipped or obscured essential text or controls at the tested viewport and text scale.
5. **Fallback integrity:** missing preferred fonts result in readable, documented fallback rather than broken layout.
6. **Accessibility:** screen-reader and keyboard checks pass for the tested controls and text content.
7. **Offline behavior:** required offline screens remain readable without network font retrieval.
8. **Evidence:** each result includes build identifier, device/browser/OS, fixture ID, font details, outcome, tester, date, and screenshot or recording where appropriate.

A failure is recorded as a defect with severity, reproduction steps, environment, and evidence. A pass in one environment must not be generalized to all environments. Numerical thresholds and release-blocking severity definitions remain subject to owner and independent QA approval.

## 6. Fixture management

- Give every fixture a stable ID, script tag, expected logical Unicode sequence, source/provenance, and reviewer.
- Store fixtures as UTF-8 text; avoid screenshots as the sole representation of a text fixture.
- Keep baseline screenshots per environment only after language review and explicit approval.
- Include both composed and decomposed test forms where meaningful.
- Never use real personal, financial, health, or account data in the corpus.

## 7. FBUD diagnostic use

The supplied FBUD package may be evaluated as an optional developer-side diagnostic aid for Unicode normalization, grapheme inspection, font metadata, and HarfBuzz shaping diagnostics after its import/API issue is resolved and its dependencies are installed in a supported development environment.

It is not an Android runtime dependency. Its Qt/PySide6 rendering path is not evidence of Android or browser rendering behavior. Android and browser results must be tested on their actual target stacks.

## 8. Execution status and next steps

- A local equivalent run of the 14 fixture-level Unicode-integrity checks completed with 14/14 passing under Node.js 22.16.0. This is limited smoke evidence, not a supported-toolchain run of the repository package command.
- The committed `test:indic-smoke` script still needs to be run through the project command under Node.js 24.x after dependency/bootstrap readiness.
- No visual rendering, font coverage, shaping, browser, Android, screen-reader, or physical-device tests are claimed as executed.
- Add executable browser/Android fixtures after the web dependency lock and Android project are reproducibly generated.
- Run P0 fixtures first, then expand to P1/P2 after script-specific review.
- Obtain independent QA review and owner approval of numerical thresholds before treating this as a release gate.
- Preserve raw evidence and defect records; do not convert proposed criteria into pass claims without test output.

## 9. Ownership and attribution

**App Owner:** Dr. Patitpaban Pal  
**Developed by:** Owner
