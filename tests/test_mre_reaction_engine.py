import math
import tempfile
import unittest
import wave
from pathlib import Path

from engine.voice.mre import (
    ReactionConfig,
    ReactionIntent,
    generate_reaction_signal,
    write_reaction_wav,
)


class MREReactionEngineTests(unittest.TestCase):
    def test_signal_is_deterministic(self):
        first = generate_reaction_signal()
        second = generate_reaction_signal()
        self.assertEqual(first, second)

    def test_signal_has_expected_length_and_finite_values(self):
        config = ReactionConfig(sample_rate=8000, cells=12)
        intent = ReactionIntent(duration_seconds=0.2)
        signal = generate_reaction_signal(intent, config)
        self.assertEqual(len(signal), 1600)
        self.assertTrue(all(math.isfinite(value) for value in signal))

    def test_signal_is_non_silent_and_bounded(self):
        signal = generate_reaction_signal()
        self.assertGreater(max(abs(value) for value in signal), 0.01)
        self.assertLessEqual(max(abs(value) for value in signal), 1.0)

    def test_intent_changes_reaction_trajectory(self):
        first = generate_reaction_signal(
            ReactionIntent(activation=0.25, persistence=0.2, release=0.2)
        )
        second = generate_reaction_signal(
            ReactionIntent(activation=0.95, persistence=0.9, release=0.8)
        )
        self.assertNotEqual(first, second)

    def test_rejects_invalid_intent(self):
        with self.assertRaises(ValueError):
            generate_reaction_signal(ReactionIntent(activation=1.2))

    def test_writes_valid_mono_pcm_wav(self):
        with tempfile.TemporaryDirectory() as directory:
            path = write_reaction_wav(Path(directory) / "mre.wav")
            with wave.open(str(path), "rb") as wav:
                self.assertEqual(wav.getnchannels(), 1)
                self.assertEqual(wav.getsampwidth(), 2)
                self.assertEqual(wav.getframerate(), 16000)
                self.assertEqual(wav.getnframes(), int(0.6 * 16000))


if __name__ == "__main__":
    unittest.main()
