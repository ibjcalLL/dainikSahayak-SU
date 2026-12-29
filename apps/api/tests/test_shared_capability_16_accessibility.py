import pytest

from dainik_sahayak_api.shared_capability_16_accessibility import AccessibilityPreferences, validate_accessibility_preferences


def test_accessibility_preferences_preserve_user_selected_settings():
    result = validate_accessibility_preferences(AccessibilityPreferences(
        text_scale=1.5, high_contrast=True, reduce_motion=True, captions_enabled=True))
    assert result["text_scale"] == 1.5
    assert result["high_contrast"] is True
    assert result["reduce_motion"] is True
    assert result["persisted"] is False


@pytest.mark.parametrize("scale", [0.79, 2.01, True, float("nan"), float("inf")])
def test_accessibility_preferences_reject_invalid_text_scale(scale):
    with pytest.raises(ValueError):
        validate_accessibility_preferences(AccessibilityPreferences(text_scale=scale))


def test_accessibility_preferences_require_typed_contract():
    with pytest.raises(ValueError):
        validate_accessibility_preferences({"text_scale": 1.5})

@pytest.mark.parametrize("scale", [float("nan"), float("inf"), float("-inf")])
def test_accessibility_preferences_reject_non_finite_text_scale(scale):
    with pytest.raises(ValueError, match="finite"):
        validate_accessibility_preferences(AccessibilityPreferences(text_scale=scale))
