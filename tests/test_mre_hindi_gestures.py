import math
import unittest

from engine.voice.mre.gestures import plan_hindi_gestures, sample_gesture_plan


class HindiGestureTests(unittest.TestCase):
    def test_sentence_creates_nonempty_plan(self):
        plan = plan_hindi_gestures("नमस्ते भारत")
        self.assertGreater(len(plan.gestures), 5)
        self.assertGreater(plan.duration, 0)

    def test_matra_changes_vowel_target(self):
        a = plan_hindi_gestures("म")
        aa = plan_hindi_gestures("मा")
        self.assertNotEqual(a.gestures[-1].target, aa.gestures[-1].target)

    def test_conjunct_has_multiple_consonant_gestures(self):
        plan = plan_hindi_gestures("क्या")
        labels = [g.label for g in plan.gestures]
        self.assertIn("consonant:क", labels)
        self.assertIn("consonant:य", labels)
        self.assertTrue(any(label.startswith("vowel:") for label in labels))

    def test_sampling_is_bounded_and_finite(self):
        samples = sample_gesture_plan(plan_hindi_gestures("भारत"), 100)
        self.assertGreater(len(samples), 0)
        for sample in samples:
            self.assertTrue(all(math.isfinite(x) and 0 <= x <= 1 for x in sample.state))

    def test_empty_text_and_invalid_rate_rejected(self):
        with self.assertRaises(ValueError):
            plan_hindi_gestures("   ")
        plan = plan_hindi_gestures("नमस्ते")
        with self.assertRaises(ValueError):
            sample_gesture_plan(plan, 10)


if __name__ == "__main__":
    unittest.main()
