import unittest
from engine.voice.frontend import analyze_hindi_text

class HindiFrontendTests(unittest.TestCase):
    def test_analysis_contains_aksharas_and_phones(self):
        result = analyze_hindi_text("नमस्ते")
        self.assertEqual(result.aksharas, ("न", "म", "स्ते"))
        self.assertEqual(result.phonemes, ("n", "ə", "m", "ə", "s", "t̪", "eː"))

    def test_empty_text_rejected(self):
        with self.assertRaises(ValueError):
            analyze_hindi_text("  ")

    def test_wrong_type_rejected(self):
        with self.assertRaises(TypeError):
            analyze_hindi_text(None)

if __name__ == "__main__":
    unittest.main()
