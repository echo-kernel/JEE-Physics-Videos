"""Hindi text front-end diagnostics for the CurioMotion Voice Lab."""
from __future__ import annotations
from dataclasses import dataclass
from .phonemes import grapheme_to_phonemes, syllabify_aksharas

@dataclass(frozen=True)
class HindiTextAnalysis:
    source_text: str
    aksharas: tuple[str, ...]
    phonemes: tuple[str, ...]

def analyze_hindi_text(text: str) -> HindiTextAnalysis:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if not text.strip():
        raise ValueError("text must not be empty")
    return HindiTextAnalysis(
        source_text=text,
        aksharas=tuple(syllabify_aksharas(text)),
        phonemes=tuple(grapheme_to_phonemes(text)),
    )
