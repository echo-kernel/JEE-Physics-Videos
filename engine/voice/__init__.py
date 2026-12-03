"""CurioMotion Voice Lab: original Hindi speech research components."""
from .synth import VoiceConfig, synthesize_vowel, write_wav
from .frontend import HindiTextAnalysis, analyze_hindi_text
__all__ = ["VoiceConfig", "synthesize_vowel", "write_wav", "HindiTextAnalysis", "analyze_hindi_text"]
