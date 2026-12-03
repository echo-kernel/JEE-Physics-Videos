import unittest

from engine.voice.mre.orthography import segment_hindi


class HindiOrthographyTests(unittest.TestCase):
    def test_independent_vowels(self):
        units = segment_hindi("अआइ")
        self.assertEqual([u.vowel for u in units], ["a", "aa", "i"])

    def test_long_vowel_and_inherent_vowel(self):
        units = segment_hindi("मामा")
        self.assertEqual([u.vowel for u in units], ["aa", "aa"])

    def test_conjuncts_are_preserved_as_clusters(self):
        units = segment_hindi("प्र क्या")
        self.assertEqual(units[0].consonants, ("प", "र"))
        self.assertEqual(units[2].consonants, ("क", "य"))
        self.assertEqual(units[2].vowel, "aa")

    def test_virama_suppresses_inherent_vowel(self):
        units = segment_hindi("स्त")
        self.assertEqual(units[0].consonants, ("स", "त"))
        self.assertEqual(units[0].vowel, "inherent_a")

    def test_trailing_halant_has_no_inherent_vowel(self):
        units = segment_hindi("क्")
        self.assertIsNone(units[0].vowel)

    def test_spaces_and_punctuation_are_retained(self):
        units = segment_hindi("नमस्ते, भारत!")
        self.assertEqual("".join(u.text for u in units), "नमस्ते, भारत!")
        self.assertIn("space", [u.kind for u in units])


if __name__ == "__main__":
    unittest.main()
