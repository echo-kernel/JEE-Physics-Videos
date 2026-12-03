import unittest

from engine.voice.mre.phones import (
    compile_orthographic_phone_candidates,
    compile_speech_events,
)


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

    def test_aspirated_stop_has_distinct_aspiration_event(self):
        events = compile_speech_events("क ख")
        kinds = [e.kind for e in events]
        self.assertEqual(kinds.count("oral_closure"), 2)
        self.assertEqual(kinds.count("release_burst"), 2)
        self.assertEqual(kinds.count("aspiration"), 1)

    def test_affricates_have_closure_and_frication_components(self):
        events = compile_speech_events("च ज")
        kinds = [e.kind for e in events]
        self.assertEqual(kinds.count("oral_closure"), 2)
        self.assertEqual(kinds.count("release_burst"), 2)
        self.assertEqual(kinds.count("turbulent_frication"), 2)

    def test_vowels_are_voiced_and_have_ordered_times(self):
        events = compile_speech_events("आ इ")
        self.assertEqual([e.kind for e in events], ["voiced_vowel", "voiced_vowel"])
        self.assertTrue(all(e.voicing == "voiced" for e in events))
        self.assertLess(events[0].end_s, events[1].start_s)

    def test_fricative_and_nasal_have_different_event_kinds(self):
        events = compile_speech_events("स म")
        kinds = [e.kind for e in events]
        self.assertIn("turbulent_frication", kinds)
        self.assertIn("nasal_murmur", kinds)
        self.assertEqual(kinds.count("turbulent_frication"), 1)
        self.assertEqual(kinds.count("nasal_murmur"), 1)

    def test_event_durations_reject_nonpositive_values(self):
        with self.assertRaises(ValueError):
            compile_speech_events("कम", vowel_duration_s=0)

    def test_word_boundary_adds_gap_without_fake_phone(self):
        events = compile_speech_events("आ आ", word_gap_s=0.2)
        self.assertEqual(len(events), 2)
        self.assertGreater(events[1].start_s - events[0].end_s, 0.19)


if __name__ == "__main__":
    unittest.main()
