"""Hindi Devanagari akshara segmentation for the MRE research frontend.

This layer preserves orthographic consonant clusters and vowel signs. It is
NOT a phoneme synthesizer and does not generate audio.
"""
from __future__ import annotations

from dataclasses import dataclass

CONSONANTS = set("कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहळक़ख़ग़ज़ड़ढ़फ़")
INDEPENDENT_VOWELS = set("अआइईउऊऋॠऌएऐओऔ")
MATRAS = set("ािीुूृॄॢेैोौ")
VIRAMA = "्"
MODIFIERS = set("ंँः़")
INDEPENDENT_SIGNS = set("ऽॐ")
VOWEL_NAMES = {
    "": "inherent_a", "ा": "aa", "ि": "i", "ी": "ii",
    "ु": "u", "ू": "uu", "ृ": "vocalic_r", "ॄ": "vocalic_rr",
    "ॢ": "vocalic_l", "े": "e", "ै": "ai", "ो": "o", "ौ": "au",
}
INDEPENDENT_VOWEL_NAMES = {
    "अ": "a", "आ": "aa", "इ": "i", "ई": "ii", "उ": "u",
    "ऊ": "uu", "ऋ": "vocalic_r", "ॠ": "vocalic_rr",
    "ऌ": "vocalic_l", "ए": "e", "ऐ": "ai", "ओ": "o", "औ": "au",
}


@dataclass(frozen=True)
class Akshara:
    """One orthographic unit, retaining the written cluster and vowel sign."""
    text: str
    consonants: tuple[str, ...] = ()
    vowel: str | None = None
    modifiers: tuple[str, ...] = ()
    kind: str = "akshara"


def segment_hindi(text: str) -> list[Akshara]:
    """Segment Devanagari text into orthographic units without guessing sounds."""
    result: list[Akshara] = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch.isspace():
            j = i + 1
            while j < len(text) and text[j].isspace():
                j += 1
            result.append(Akshara(text[i:j], kind="space"))
            i = j
            continue
        if ch in INDEPENDENT_VOWELS:
            result.append(Akshara(ch, vowel=INDEPENDENT_VOWEL_NAMES[ch], kind="vowel"))
            i += 1
            continue
        if ch in CONSONANTS:
            start = i
            cluster = [ch]
            i += 1
            explicit_halant = False
            while i < len(text) and text[i] == VIRAMA:
                if i + 1 < len(text) and text[i + 1] in CONSONANTS:
                    cluster.append(text[i + 1])
                    i += 2
                else:
                    explicit_halant = True
                    i += 1
                    break
            matra = ""
            if i < len(text) and text[i] in MATRAS:
                matra = text[i]
                i += 1
            modifiers = []
            while i < len(text) and text[i] in MODIFIERS:
                modifiers.append(text[i])
                i += 1
            vowel = None if explicit_halant else VOWEL_NAMES[matra]
            result.append(Akshara(
                text[start:i], tuple(cluster), vowel, tuple(modifiers), "akshara",
            ))
            continue
        if ch in INDEPENDENT_SIGNS or ch in MODIFIERS or ch in MATRAS or ch == VIRAMA:
            result.append(Akshara(ch, modifiers=(ch,), kind="sign"))
        else:
            result.append(Akshara(ch, kind="other"))
        i += 1
    return result
