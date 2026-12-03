import tempfile
import unittest
from pathlib import Path
from engine.voice.speech import synthesize_phoneme, synthesize_phonemes, synthesize_hindi, render_hindi_wav
from engine.voice.synth import VoiceConfig

class ConnectedSpeechTests(unittest.TestCase):
    def setUp(self):
        self.config = VoiceConfig(duration_seconds=0.10)

    def test_vowel_unit(self):
        self.assertGreater(len(synthesize_phoneme("aː", self.config)), 100)

    def test_fricative_unit(self):
        self.assertGreater(len(synthesize_phoneme("s", self.config)), 100)

    def test_aspirated_stop_unit(self):
        self.assertGreater(len(synthesize_phoneme("kʰ", self.config)), 100)

    def test_pause_is_silence(self):
        self.assertTrue(all(x == 0 for x in synthesize_phoneme("<pause>", self.config)))

    def test_sequence_is_deterministic(self):
        phones = ["n", "ə", "m", "ə"]
        self.assertEqual(synthesize_phonemes(phones, self.config), synthesize_phonemes(phones, self.config))

    def test_hindi_sentence_produces_audio(self):
        audio = synthesize_hindi("नमस्ते", self.config)
        self.assertGreater(len(audio), 1000)
        self.assertGreater(max(abs(x) for x in audio), 0.01)

    def test_wav_render(self):
        with tempfile.TemporaryDirectory() as folder:
            target = str(Path(folder) / "hello.wav")
            self.assertEqual(render_hindi_wav("नमस्ते", target, self.config), target)
            self.assertTrue(Path(target).exists())

if __name__ == "__main__":
    unittest.main()
