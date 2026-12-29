from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class AccessibilityPreferences:
    text_scale: float = 1.0
    high_contrast: bool = False
    reduce_motion: bool = False
    screen_reader_optimised: bool = False
    captions_enabled: bool = True
    keyboard_navigation: bool = True


def validate_accessibility_preferences(preferences: AccessibilityPreferences) -> dict:
    if not isinstance(preferences, AccessibilityPreferences):
        raise ValueError("Use the typed accessibility preference contract.")
    if isinstance(preferences.text_scale, bool) or not isinstance(preferences.text_scale, (int, float)):
        raise ValueError("Text scale must be numeric.")
    if not isfinite(preferences.text_scale):
        raise ValueError("Text scale must be finite.")
    if not 0.8 <= preferences.text_scale <= 2.0:
        raise ValueError("Text scale must be between 0.8 and 2.0.")
    for value in (preferences.high_contrast, preferences.reduce_motion, preferences.screen_reader_optimised,
                  preferences.captions_enabled, preferences.keyboard_navigation):
        if not isinstance(value, bool):
            raise ValueError("Accessibility toggles must be boolean.")
    return {"text_scale": round(float(preferences.text_scale), 2),
            "high_contrast": preferences.high_contrast, "reduce_motion": preferences.reduce_motion,
            "screen_reader_optimised": preferences.screen_reader_optimised,
            "captions_enabled": preferences.captions_enabled,
            "keyboard_navigation": preferences.keyboard_navigation,
            "preference_validation": "passed", "persisted": False,
            "notice": "Preference validation only; each UI component must still demonstrate accessible behaviour in testing."}
