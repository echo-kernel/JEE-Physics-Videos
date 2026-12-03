"""Small, dependency-free DSP utilities for voice research."""
from __future__ import annotations
import math
from typing import Iterable

def rms(samples: Iterable[float]) -> float:
    values = list(samples)
    if not values:
        return 0.0
    return math.sqrt(sum(x*x for x in values) / len(values))

def normalize(samples: list[float], peak: float = 0.92) -> list[float]:
    if not samples:
        return []
    scale = max(abs(x) for x in samples)
    if scale == 0:
        return samples[:]
    factor = peak / scale
    return [max(-1.0, min(1.0, x * factor)) for x in samples]

def hz_to_midi(frequency: float) -> float:
    if frequency <= 0:
        raise ValueError("frequency must be positive")
    return 69.0 + 12.0 * math.log2(frequency / 440.0)

def midi_to_hz(note: float) -> float:
    return 440.0 * (2.0 ** ((note - 69.0) / 12.0))

def hann(position: float) -> float:
    """Hann envelope for position in [0, 1]."""
    if not 0.0 <= position <= 1.0:
        raise ValueError("position must be in [0, 1]")
    return 0.5 - 0.5 * math.cos(2.0 * math.pi * position)

def one_pole_lowpass(samples: list[float], cutoff_hz: float, sample_rate: int) -> list[float]:
    if not 0 < cutoff_hz < sample_rate / 2:
        raise ValueError("cutoff must be between 0 and Nyquist")
    alpha = 1.0 - math.exp(-2.0 * math.pi * cutoff_hz / sample_rate)
    out, state = [], 0.0
    for sample in samples:
        state += alpha * (sample - state)
        out.append(state)
    return out
