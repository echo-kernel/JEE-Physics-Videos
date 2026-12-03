"""Starter Devanagari-to-phoneme mapping for CurioMotion Voice Lab.

This is a transparent rule-based baseline, not a complete Hindi G2P system.
It preserves an explicit inherent schwa rather than guessing complex schwa deletion.
"""
from __future__ import annotations

INDEPENDENT_VOWELS = {
    "अ":"ə", "आ":"aː", "इ":"ɪ", "ई":"iː", "उ":"ʊ", "ऊ":"uː",
    "ऋ":"r̩", "ए":"eː", "ऐ":"ɛː", "ओ":"oː", "औ":"ɔː",
}
VOWEL_SIGNS = {
    "ा":"aː", "ि":"ɪ", "ी":"iː", "ु":"ʊ", "ू":"uː",
    "ृ":"r̩", "े":"eː", "ै":"ɛː", "ो":"oː", "ौ":"ɔː", "ॅ":"æ", "ॉ":"ɔ",
}
CONSONANTS = {
    "क":"k", "ख":"kʰ", "ग":"ɡ", "घ":"ɡʱ", "ङ":"ŋ",
    "च":"t͡ʃ", "छ":"t͡ʃʰ", "ज":"d͡ʒ", "झ":"d͡ʒʱ", "ञ":"ɲ",
    "ट":"ʈ", "ठ":"ʈʰ", "ड":"ɖ", "ढ":"ɖʱ", "ण":"ɳ",
    "त":"t̪", "थ":"t̪ʰ", "द":"d̪", "ध":"d̪ʱ", "न":"n",
    "प":"p", "फ":"pʰ", "ब":"b", "भ":"bʱ", "म":"m",
    "य":"j", "र":"ɾ", "ल":"l", "व":"ʋ",
    "श":"ʃ", "ष":"ʂ", "स":"s", "ह":"ɦ",
    "क़":"q", "ख़":"x", "ग़":"ɣ", "ज़":"z", "ड़":"ɽ", "ढ़":"ɽʱ", "फ़":"f",
}
SIGNS = {"ं":"̃", "ँ":"̃", "ः":"h"}
VIRAMA = "्"
NUKTA = "़"
AVAGRAHA = "ऽ"
PUNCTUATION = set("।॥,.!?;:—-()[]{}\"'“”‘’\n\t ")

def _read_consonant(text: str, index: int) -> tuple[str, int] | None:
    char = text[index]
    if char in CONSONANTS:
        if index + 1 < len(text) and text[index + 1] == NUKTA:
            nukta_form = char + NUKTA
            # Prefer the explicit precomposed mapping when available.
            mapping = {"क":"क़", "ख":"ख़", "ग":"ग़", "ज":"ज़", "ड":"ड़", "ढ":"ढ़", "फ":"फ़"}
            if char in mapping:
                return CONSONANTS[mapping[char]], index + 2
        return CONSONANTS[char], index + 1
    return None

def grapheme_to_phonemes(text: str) -> list[str]:
    """Convert supported Devanagari into an approximate IPA token sequence."""
    result: list[str] = []
    i = 0
    while i < len(text):
        char = text[i]
        if char in PUNCTUATION:
            if char.strip():
                result.append({"।":"<pause>", "॥":"<pause>", ",":"<short_pause>", ".":"<pause>", "!":"<pause>", "?":"<pause>"}.get(char, "<pause>"))
            i += 1
            continue
        if char in INDEPENDENT_VOWELS:
            result.append(INDEPENDENT_VOWELS[char]); i += 1; continue
        if char in SIGNS:
            result.append(SIGNS[char]); i += 1; continue
        if char == AVAGRAHA:
            result.append("ə"); i += 1; continue
        consonant = _read_consonant(text, i)
        if consonant:
            phone, next_i = consonant
            i = next_i
            if i < len(text) and text[i] == VIRAMA:
                result.append(phone); i += 1
                continue
            result.append(phone)
            if i < len(text) and text[i] in VOWEL_SIGNS:
                result.append(VOWEL_SIGNS[text[i]]); i += 1
            else:
                # Hindi consonants carry an inherent schwa in this baseline.
                result.append("ə")
            continue
        # Unsupported code points are surfaced, not silently mispronounced.
        if "\u0900" <= char <= "\u097f":
            raise ValueError(f"Unsupported Devanagari character U+{ord(char):04X}: {char}")
        # Keep non-Devanagari text as a boundary token for future mixed-script handling.
        result.append(f"<char:{char}>")
        i += 1
    return result

def syllabify_aksharas(text: str) -> list[str]:
    """Group Devanagari consonant clusters and vowel signs into orthographic aksharas.

    This is an orthographic grouping helper, not a phonological syllable detector.
    Punctuation and whitespace are retained as standalone groups.
    """
    groups: list[str] = []
    i = 0
    while i < len(text):
        start = i
        if text[i].isspace() or text[i] in PUNCTUATION:
            groups.append(text[i]); i += 1; continue
        if text[i] in INDEPENDENT_VOWELS or text[i] in SIGNS or text[i] == AVAGRAHA:
            groups.append(text[i]); i += 1; continue
        consonant = _read_consonant(text, i)
        if consonant:
            _, i = consonant
            while i < len(text) and text[i] == VIRAMA:
                i += 1
                next_consonant = _read_consonant(text, i) if i < len(text) else None
                if not next_consonant:
                    break
                _, i = next_consonant
            if i < len(text) and text[i] in VOWEL_SIGNS:
                i += 1
            if i < len(text) and text[i] in SIGNS:
                i += 1
            groups.append(text[start:i])
            continue
        if "\u0900" <= text[i] <= "\u097f":
            raise ValueError(f"Unsupported Devanagari character U+{ord(text[i]):04X}: {text[i]}")
        groups.append(text[i]); i += 1
    return groups
