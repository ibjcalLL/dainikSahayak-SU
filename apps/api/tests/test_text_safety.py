from __future__ import annotations

import unittest

from dainik_sahayak_api.text_safety import clean_plain_text, clean_user_label, normalise_safe_text


class SharedTextSafetyTests(unittest.TestCase):
    def test_clean_plain_text_normalizes_and_rejects_line_separators(self) -> None:
        self.assertEqual(clean_plain_text("  e\u0301  "), "é")
        with self.assertRaisesRegex(ValueError, "plain text"):
            clean_plain_text("bad\ntext")

    def test_clean_user_label_preserves_indic_joiners_and_rejects_controls(self) -> None:
        self.assertEqual(clean_user_label("  नमस्\u200dते  "), "नमस्\u200dते")
        with self.assertRaisesRegex(ValueError, "Control characters"):
            clean_user_label("bad\u202etext")

    def test_normalise_safe_text_preserves_joiners_and_rejects_directional_controls(self) -> None:
        self.assertEqual(normalise_safe_text("  नमस्\u200cते  "), "नमस्\u200cते")
        with self.assertRaisesRegex(ValueError, "directional formatting"):
            normalise_safe_text("bad\u202etext")


if __name__ == "__main__":
    unittest.main()
