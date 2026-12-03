import unittest

from engine.voice.mre.phones import compile_orthographic_phone_candidates


class HindiPhoneCandidateTests(unittest.TestCase):
    def test_aspiration_and_place_contrasts_are_distinct(self):
        phones = compile_orthographic_phone_candidates("त थ ट ठ प फ")
        symbols = [p.symbol for p in phones if p.kind == "consonant"]
        self.assertEqual(symbols, ["t̪", "t̪ʰ", "ʈ", "ʈʰ", "p", "pʰ"])

    def test_inherent_schwa_is_marked_unresolved(self):
        phones = compile_orthographic_phone_candidates("कम")
        vowels = [p for p in phones if p.kind == "vowel"]
        self.assertEqual([p.symbol for p in vowels], ["ə", "ə"])
        self.assertTrue(all(p.certainty == "schwa_unresolved" for p in vowels))

    def test_explicit_matra_and_independent_vowel(self):
        phones = compile_orthographic_phone_candidates("का ई")
        vowels = [p for p in phones if p.kind == "vowel"]
        self.assertEqual([p.symbol for p in vowels], ["aː", "iː"])
        self.assertTrue(all(p.certainty == "explicit" for p in vowels))

    def test_halant_suppresses_vowel_candidate(self):
        phones = compile_orthographic_phone_candidates("क्")
        self.assertEqual([p.symbol for p in phones], ["k"])

    def test_nasalization_is_not_confused_with_vowel(self):
        phones = compile_orthographic_phone_candidates("माँ")
        self.assertIn("chandrabindu", [p.symbol for p in phones])
        self.assertEqual([p.symbol for p in phones if p.kind == "vowel"], ["aː"])

    def test_invalid_text(self):
        with self.assertRaises(ValueError):
            compile_orthographic_phone_candidates("  ")


if __name__ == "__main__":
    unittest.main()
