"""CurioMotion Voice Lab: original Hindi speech research components."""
from .synth import VoiceConfig, synthesize_vowel, write_wav
from .frontend import HindiTextAnalysis, analyze_hindi_text
from .speech import synthesize_hindi, synthesize_phonemes
__all__ = ["VoiceConfig", "synthesize_vowel", "write_wav", "HindiTextAnalysis", "analyze_hindi_text", "synthesize_hindi", "synthesize_phonemes"]
