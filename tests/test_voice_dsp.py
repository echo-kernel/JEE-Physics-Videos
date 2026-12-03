import tempfile
import unittest
from pathlib import Path

from engine.voice.dsp import hz_to_midi, midi_to_hz, normalize, rms
from engine.voice.hindi_inventory import VOWELS
from engine.voice.synth import VoiceConfig, synthesize_vowel, write_wav

class VoiceDSPTests(unittest.TestCase):
    def test_pitch_conversion_round_trip(self):
        self.assertAlmostEqual(midi_to_hz(hz_to_midi(118.0)), 118.0, places=6)

    def test_normalize_peak(self):
        result = normalize([0.2, -0.4, 0.1])
        self.assertAlmostEqual(max(abs(x) for x in result), 0.92, places=6)

    def test_synthesize_each_hindi_vowel(self):
        config = VoiceConfig(duration_seconds=0.12)
        for vowel in VOWELS:
            with self.subTest(vowel=vowel):
                samples = synthesize_vowel(vowel, config)
                self.assertEqual(len(samples), int(config.sample_rate * config.duration_seconds))
                self.assertGreater(rms(samples), 0.01)
                self.assertLessEqual(max(abs(x) for x in samples), 1.0)

    def test_unknown_vowel_rejected(self):
        with self.assertRaises(ValueError):
            synthesize_vowel("क")

    def test_wav_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "test.wav"
            write_wav(path, [0.0, 0.25, -0.25], 24000)
            self.assertTrue(path.exists())
            self.assertGreater(path.stat().st_size, 44)

if __name__ == "__main__":
    unittest.main()
