"""Continuous articulatory gesture planning prototype for Hindi text.

This creates control trajectories only. It is not an acoustic synthesizer and
makes no claim that the trajectories are physiologically validated.
"""
from __future__ import annotations

from dataclasses import dataclass
import math

from .orthography import Akshara, segment_hindi

# State dimensions, each normalised to [0, 1]:
# jaw opening, tongue height, tongue frontness, lip rounding,
# lip aperture, velum opening, glottal voicing.
NEUTRAL = (0.28, 0.52, 0.50, 0.08, 0.30, 0.12, 0.18)

VOWEL_TARGETS = {
    "a": (0.76, 0.30, 0.50, 0.05, 0.78, 0.08, 0.95),
    "aa": (0.92, 0.18, 0.52, 0.04, 0.88, 0.08, 0.95),
    "i": (0.22, 0.91, 0.90, 0.02, 0.38, 0.08, 0.95),
    "ii": (0.18, 0.96, 0.92, 0.02, 0.34, 0.08, 0.95),
    "u": (0.25, 0.85, 0.12, 0.92, 0.20, 0.08, 0.95),
    "uu": (0.20, 0.90, 0.10, 0.98, 0.16, 0.08, 0.95),
    "e": (0.42, 0.72, 0.78, 0.05, 0.54, 0.08, 0.95),
    "ai": (0.68, 0.55, 0.72, 0.03, 0.72, 0.08, 0.95),
    "o": (0.46, 0.66, 0.18, 0.70, 0.44, 0.08, 0.95),
    "au": (0.72, 0.44, 0.20, 0.58, 0.68, 0.08, 0.95),
    "vocalic_r": (0.38, 0.65, 0.52, 0.10, 0.38, 0.08, 0.95),
    "vocalic_rr": (0.38, 0.65, 0.52, 0.10, 0.38, 0.08, 0.95),
    "vocalic_l": (0.38, 0.65, 0.70, 0.08, 0.40, 0.08, 0.95),
}

# Coarse place/manner targets, not IPA-to-audio templates.
CONSONANT_TARGETS = {
    "bilabial_stop": (0.12, 0.50, 0.50, 0.05, 0.02, 0.08, 0.18),
    "bilabial_nasal": (0.12, 0.50, 0.50, 0.05, 0.02, 0.92, 0.90),
    "labiodental": (0.22, 0.50, 0.50, 0.02, 0.10, 0.08, 0.45),
    "dental": (0.18, 0.48, 0.78, 0.02, 0.12, 0.08, 0.45),
    "retroflex": (0.20, 0.45, 0.36, 0.02, 0.10, 0.08, 0.45),
    "palatal": (0.22, 0.78, 0.88, 0.02, 0.16, 0.08, 0.45),
    "velar": (0.20, 0.75, 0.12, 0.02, 0.12, 0.08, 0.45),
    "glottal": (0.42, 0.50, 0.50, 0.04, 0.30, 0.08, 0.18),
    "approximant": (0.34, 0.60, 0.52, 0.10, 0.32, 0.08, 0.85),
    "sibilant": (0.18, 0.60, 0.78, 0.02, 0.08, 0.08, 0.18),
}

BILABIAL = set("पफबभम")
LABIODENTAL = set("वफ़")
DENTAL = set("तथदधन")
RETROFLEX = set("टठडढणड़ढ़")
PALATAL = set("चछजझञयश")
VELAR = set("कखगघङक़ख़ग़")
APPROXIMANTS = set("यरलळ")
SIBILANTS = set("सषज़")
NASALS = set("म न ङ ञ ण".replace(" ", ""))


@dataclass(frozen=True)
class Gesture:
    label: str
    start: float
    end: float
    target: tuple[float, ...]


@dataclass(frozen=True)
class GesturePlan:
    text: str
    gestures: tuple[Gesture, ...]
    duration: float


@dataclass(frozen=True)
class GestureSample:
    time: float
    state: tuple[float, ...]


def _consonant_target(ch: str) -> tuple[float, ...]:
    if ch in NASALS:
        group = "bilabial_nasal" if ch == "म" else (
            "dental" if ch == "न" else "retroflex" if ch == "ण" else
            "palatal" if ch == "ञ" else "velar"
        )
        target = list(CONSONANT_TARGETS[group])
        target[5] = 0.95
        target[6] = 0.92
        return tuple(target)
    group = (
        "bilabial_stop" if ch in BILABIAL else
        "labiodental" if ch in LABIODENTAL else
        "dental" if ch in DENTAL else
        "retroflex" if ch in RETROFLEX else
        "palatal" if ch in PALATAL else
        "velar" if ch in VELAR else
        "approximant" if ch in APPROXIMANTS else
        "sibilant" if ch in SIBILANTS else "glottal"
    )
    target = list(CONSONANT_TARGETS[group])
    if ch in "बभदधडढगघजझ":
        target[6] = 0.85
    if ch in "फथठछख":
        target[6] = 0.12
    if ch in "ह":
        target[6] = 0.30
    return tuple(target)


def _unit_gestures(unit: Akshara, start: float) -> tuple[list[Gesture], float]:
    gestures: list[Gesture] = []
    cursor = start
    if unit.kind == "space":
        duration = 0.12
        gestures.append(Gesture("word_pause", cursor, cursor + duration, NEUTRAL))
        return gestures, duration
    if unit.kind == "other" or unit.kind == "sign":
        duration = 0.035
        gestures.append(Gesture("boundary", cursor, cursor + duration, NEUTRAL))
        return gestures, duration

    consonants = unit.consonants
    for index, consonant in enumerate(consonants):
        duration = 0.055
        label = f"consonant:{consonant}"
        gestures.append(Gesture(label, cursor, cursor + duration, _consonant_target(consonant)))
        cursor += duration * 0.82  # small coarticulatory overlap
    if unit.vowel is not None:
        target = VOWEL_TARGETS.get(unit.vowel, VOWEL_TARGETS["a"])
        duration = 0.115 if unit.vowel in ("aa", "ii", "uu") else 0.085
        gestures.append(Gesture(f"vowel:{unit.vowel}", cursor, cursor + duration, target))
        cursor += duration * 0.82
    for modifier in unit.modifiers:
        if modifier in ("ं", "ँ"):
            target = list(NEUTRAL)
            target[5] = 0.92
            target[6] = 0.92
            gestures.append(Gesture("nasal_modifier", cursor, cursor + 0.055, tuple(target)))
            cursor += 0.045
        elif modifier == "ः":
            gestures.append(Gesture("breathy_release", cursor, cursor + 0.045,
                                    (0.35, 0.50, 0.50, 0.05, 0.35, 0.08, 0.12)))
            cursor += 0.04
    return gestures, max(0.04, cursor - start)


def plan_hindi_gestures(text: str) -> GesturePlan:
    """Create a continuous-time control plan from Hindi orthographic units."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("text must be a non-empty string")
    units = segment_hindi(text)
    gestures: list[Gesture] = []
    cursor = 0.0
    for unit in units:
        unit_gestures, duration = _unit_gestures(unit, cursor)
        gestures.extend(unit_gestures)
        cursor += duration
    return GesturePlan(text, tuple(gestures), cursor)


def sample_gesture_plan(plan: GesturePlan, sample_rate: int = 200) -> list[GestureSample]:
    """Sample the gesture plan using smoothstep transitions between targets."""
    if sample_rate < 20 or sample_rate > 2000:
        raise ValueError("sample_rate must be between 20 and 2000 Hz")
    if not plan.gestures or plan.duration <= 0:
        return []
    samples: list[GestureSample] = []
    ordered = sorted(plan.gestures, key=lambda g: (g.start, g.end))
    count = max(1, int(math.ceil(plan.duration * sample_rate)))
    for index in range(count):
        t = index / sample_rate
        active = [g for g in ordered if g.start <= t <= g.end]
        if not active:
            previous = [g for g in ordered if g.end < t]
            state = previous[-1].target if previous else NEUTRAL
        else:
            gesture = active[-1]
            progress = min(1.0, max(0.0, (t - gesture.start) / max(1e-9, gesture.end - gesture.start)))
            blend = progress * progress * (3.0 - 2.0 * progress)
            prior = ordered[max(0, ordered.index(gesture) - 1)].target if ordered.index(gesture) else NEUTRAL
            state = tuple(prior[i] + (gesture.target[i] - prior[i]) * blend for i in range(7))
        samples.append(GestureSample(t, tuple(min(1.0, max(0.0, x)) for x in state)))
    return samples
