import unittest
from engine.voice.phonemes import grapheme_to_phonemes, syllabify_aksharas

class HindiPhonemeTests(unittest.TestCase):
    def test_independent_vowel(self):
        self.assertEqual(grapheme_to_phonemes("आ"), ["aː"])

    def test_consonant_with_inherent_schwa(self):
        self.assertEqual(grapheme_to_phonemes("क"), ["k", "ə"])

    def test_consonant_with_matra(self):
        self.assertEqual(grapheme_to_phonemes("की"), ["k", "iː"])

    def test_virama_cluster(self):
        self.assertEqual(grapheme_to_phonemes("क्त"), ["k", "t̪", "ə"])

    def test_nasal_sign_and_pause(self):
        self.assertEqual(grapheme_to_phonemes("हाँ।"), ["ɦ", "aː", "̃", "<pause>"])

    def test_word_example(self):
        self.assertEqual(grapheme_to_phonemes("नमस्ते"), ["n", "ə", "m", "ə", "s", "t̪", "eː"])

    def test_akshara_grouping(self):
        self.assertEqual(syllabify_aksharas("नमस्ते।"), ["न", "म", "स्ते", "।"])

    def test_unknown_devanagari_is_reported(self):
        with self.assertRaises(ValueError):
            grapheme_to_phonemes("ॐ")

if __name__ == "__main__":
    unittest.main()
