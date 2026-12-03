import math
import unittest
from engine.voice.mre.gestures import plan_hindi_gestures, sample_gesture_plan
from engine.voice.mre.acoustics import render_gesture_audio

class GestureAcousticTests(unittest.TestCase):
    def test_sentence_signal_is_finite_and_bounded(self):
        frames = sample_gesture_plan(plan_hindi_gestures("नमस्ते भारत"), 200)
        audio = render_gesture_audio(frames, 8000)
        self.assertGreater(len(audio), 1000)
        self.assertTrue(all(math.isfinite(x) and -1 <= x <= 1 for x in audio))
        self.assertGreater(max(map(abs, audio)), 0.00001)
    def test_seed_is_deterministic(self):
        frames = sample_gesture_plan(plan_hindi_gestures("भारत"), 100)
        self.assertEqual(render_gesture_audio(frames,8000,seed=12),
                         render_gesture_audio(frames,8000,seed=12))
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError): render_gesture_audio([])
        frames = sample_gesture_plan(plan_hindi_gestures("हिंदी"),100)
        with self.assertRaises(ValueError): render_gesture_audio(frames,4000)
        with self.assertRaises(ValueError): render_gesture_audio(frames,f0_hz=400)

if __name__ == "__main__": unittest.main()
