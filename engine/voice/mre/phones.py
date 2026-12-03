"""Hindi phone inventory and transparent phone-event compiler.

The compiler is a timing/feature scaffold, not an acoustic renderer. Its
categories are deliberately inspectable and must be validated against Hindi
phonetics before being treated as a production pronunciation model.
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


@dataclass(frozen=True)
class SpeechEvent:
    phone: str
    kind: str
    start_s: float
    end_s: float
    place: str = "none"
    voicing: str = "unspecified"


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

# Broad, deliberately coarse place labels used by the event scaffold.
PLACE = {
    "k": "velar", "ɡ": "velar", "ŋ": "velar",
    "t͡ʃ": "palatal", "d͡ʒ": "palatal", "ɲ": "palatal",
    "ʈ": "retroflex", "ɖ": "retroflex", "ɳ": "retroflex",
    "t̪": "dental", "d̪": "dental", "n": "alveolar_or_dental",
    "p": "bilabial", "b": "bilabial", "m": "bilabial",
    "j": "palatal", "ɾ": "alveolar", "l": "alveolar",
    "ʋ": "labiodental_or_bilabial",
    "ʃ": "postalveolar", "ʂ": "retroflex", "s": "dental_or_alveolar",
    "ɦ": "glottal", "q": "uvular", "x": "velar_or_uvular",
    "ɣ": "velar_or_uvular", "z": "alveolar", "ɽ": "retroflex",
    "f": "labiodental", "ɭ": "retroflex",
}
STOP_BASES = {"k", "ɡ", "ʈ", "ɖ", "t̪", "d̪", "p", "b", "q"}
FRICATIVES = {"ʃ", "ʂ", "s", "ɦ", "x", "ɣ", "z", "f"}
AFFRICATES = {"t͡ʃ", "d͡ʒ"}
NASALS = {"ŋ", "ɲ", "ɳ", "n", "m"}
APPROXIMANTS = {"j", "ʋ", "l", "ɭ"}
VOWELS = set(VOWEL_PHONES.values())


def compile_orthographic_phone_candidates(text: str) -> list[PhoneCandidate]:
    """Map written units to phone candidates without guessing schwa deletion."""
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
                CONSONANT_PHONES.get(consonant, consonant), "consonant", consonant,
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


def _base_phone(phone: str) -> str:
    return phone.replace("ʰ", "").replace("ʱ", "")


def _is_aspirated(phone: str) -> bool:
    return "ʰ" in phone or "ʱ" in phone


def compile_speech_events(
    text: str,
    *,
    vowel_duration_s: float = 0.12,
    consonant_duration_s: float = 0.08,
    word_gap_s: float = 0.06,
) -> list[SpeechEvent]:
    """Compile phone candidates into inspectable coarse causal event timelines.

    Durations are engineering defaults, not measured Hindi phone durations.
    Inherent schwas are retained as unresolved candidates; no lexical deletion
    is attempted. Events are sequential in this first version (no coarticulation).
    """
    for name, value in (("vowel_duration_s", vowel_duration_s),
                        ("consonant_duration_s", consonant_duration_s),
                        ("word_gap_s", word_gap_s)):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError(f"{name} must be positive")
    candidates = compile_orthographic_phone_candidates(text)
    events: list[SpeechEvent] = []
    t = 0.0

    def add(phone: str, kind: str, duration: float, place: str, voicing: str) -> None:
        nonlocal t
        events.append(SpeechEvent(phone, kind, round(t, 6), round(t + duration, 6), place, voicing))
        t += duration

    for candidate in candidates:
        phone = candidate.symbol
        if candidate.kind == "boundary":
            if phone.isspace():
                t += word_gap_s
            elif phone in "।!?.,;:":
                t += word_gap_s * (2.0 if phone in "।!?" else 1.0)
            continue
        if candidate.kind == "vowel":
            add(phone, "voiced_vowel", vowel_duration_s, "vocalic", "voiced")
            continue
        if candidate.kind == "nasalization":
            add(phone, "nasal_coupling", consonant_duration_s * 0.5, "nasal", "voiced")
            continue
        if candidate.kind == "release":
            add(phone, "frication_or_release", consonant_duration_s * 0.5, "glottal", "unvoiced")
            continue
        if candidate.kind != "consonant":
            continue

        base = _base_phone(phone)
        place = PLACE.get(base, "unclassified")
        if base in STOP_BASES:
            add(phone, "oral_closure", consonant_duration_s * 0.55, place,
                "voiced" if base in {"ɡ", "ɖ", "d̪", "b"} else "unvoiced")
            add(phone, "release_burst", consonant_duration_s * 0.05, place, "unvoiced")
            if _is_aspirated(phone):
                add(phone, "aspiration", consonant_duration_s * 0.40, place, "unvoiced")
        elif base in AFFRICATES:
            add(phone, "oral_closure", consonant_duration_s * 0.45, place,
                "voiced" if base == "d͡ʒ" else "unvoiced")
            add(phone, "release_burst", consonant_duration_s * 0.05, place, "unvoiced")
            add(phone, "turbulent_frication", consonant_duration_s * 0.50, place,
                "voiced" if base == "d͡ʒ" else "unvoiced")
            if _is_aspirated(phone):
                add(phone, "aspiration", consonant_duration_s * 0.20, place, "unvoiced")
        elif base in FRICATIVES:
            add(phone, "turbulent_frication", consonant_duration_s, place,
                "voiced" if base in {"ɦ", "ɣ", "z"} else "unvoiced")
        elif base in NASALS:
            add(phone, "nasal_murmur", consonant_duration_s, place, "voiced")
        elif base in APPROXIMANTS or base in {"ɾ", "ɽ"}:
            add(phone, "approximant_or_tap", consonant_duration_s, place, "voiced")
        else:
            add(phone, "unclassified_consonant", consonant_duration_s, place, "unspecified")
    return events
