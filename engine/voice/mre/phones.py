"""Hindi phone inventory and orthographic phone-candidate compiler.

This is deliberately not a complete grapheme-to-phoneme system: inherent-schwa
deletion and lexical pronunciation are unresolved and are marked explicitly.
"""
from __future__ import annotations

from dataclasses import dataclass
from .orthography import segment_hindi


@dataclass(frozen=True)
class PhoneCandidate:
    symbol: str
    kind: str
    source_text: str
    certainty: str = "explicit"


CONSONANT_PHONES = {
    "क": "k", "ख": "kʰ", "ग": "ɡ", "घ": "ɡʱ", "ङ": "ŋ",
    "च": "t͡ʃ", "छ": "t͡ʃʰ", "ज": "d͡ʒ", "झ": "d͡ʒʱ", "ञ": "ɲ",
    "ट": "ʈ", "ठ": "ʈʰ", "ड": "ɖ", "ढ": "ɖʱ", "ण": "ɳ",
    "त": "t̪", "थ": "t̪ʰ", "द": "d̪", "ध": "d̪ʱ", "न": "n",
    "प": "p", "फ": "pʰ", "ब": "b", "भ": "bʱ", "म": "m",
    "य": "j", "र": "ɾ", "ल": "l", "व": "ʋ",
    "श": "ʃ", "ष": "ʂ", "स": "s", "ह": "ɦ",
    "ळ": "ɭ", "क़": "q", "ख़": "x", "ग़": "ɣ",
    "ज़": "z", "ड़": "ɽ", "ढ़": "ɽʱ", "फ़": "f",
}
VOWEL_PHONES = {
    "a": "ə", "inherent_a": "ə", "aa": "aː", "i": "ɪ", "ii": "iː",
    "u": "ʊ", "uu": "uː", "vocalic_r": "r̩",
    "vocalic_rr": "r̩ː", "vocalic_l": "l̩",
    "e": "eː", "ai": "ɛː", "o": "oː", "au": "ɔː",
}
NASAL_MARKS = {"ं": "anusvara", "ँ": "chandrabindu"}


def compile_orthographic_phone_candidates(text: str) -> list[PhoneCandidate]:
    """Map written units to phone candidates without guessing schwa deletion.

    A consonant with an inherent vowel gets a candidate marked
    certainty='schwa_unresolved'. A virama-suppressed vowel emits none.
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("text must be a non-empty string")

    result: list[PhoneCandidate] = []
    for unit in segment_hindi(text):
        if unit.kind == "space":
            result.append(PhoneCandidate(" ", "boundary", unit.text))
            continue
        if unit.kind in ("other", "sign"):
            result.append(PhoneCandidate(unit.text, "boundary", unit.text))
            continue
        if unit.kind == "vowel":
            result.append(PhoneCandidate(VOWEL_PHONES[unit.vowel], "vowel", unit.text))
            continue

        for consonant in unit.consonants:
            result.append(PhoneCandidate(
                CONSONANT_PHONES.get(consonant, consonant),
                "consonant", consonant,
            ))

        if unit.vowel is not None:
            unresolved = unit.vowel == "inherent_a"
            result.append(PhoneCandidate(
                VOWEL_PHONES[unit.vowel], "vowel", unit.text,
                "schwa_unresolved" if unresolved else "explicit",
            ))

        for modifier in unit.modifiers:
            if modifier in NASAL_MARKS:
                result.append(PhoneCandidate(NASAL_MARKS[modifier], "nasalization", modifier))
            elif modifier == "ः":
                result.append(PhoneCandidate("visarga", "release", modifier))

    return result
