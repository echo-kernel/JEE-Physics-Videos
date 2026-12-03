"""Experimental source-filter vowel synthesizer.

This is a DSP proof-of-concept, not yet a natural Hindi text-to-speech engine.
It synthesizes isolated voiced vowel sounds from a harmonic source shaped by
broad formant peaks. Consonants, coarticulation, prosody and learned speech
generation are later milestones.
"""
from __future__ import annotations
from dataclasses import dataclass
import math
import struct
import wave
from pathlib import Path
from .dsp import normalize
from .hindi_inventory import VOWELS

@dataclass(frozen=True)
class VoiceConfig:
    sample_rate: int = 24000
    male_pitch_hz: float = 118.0
    duration_seconds: float = 0.65
    formant_bandwidth_hz: float = 90.0
    harmonics: int = 90

    def validate(self) -> None:
        if self.sample_rate < 8000:
            raise ValueError("sample_rate must be at least 8000")
        if not 60 <= self.male_pitch_hz <= 240:
            raise ValueError("male_pitch_hz must be in 60..240 Hz")
        if self.duration_seconds <= 0 or self.duration_seconds > 10:
            raise ValueError("duration_seconds must be in (0, 10]")
        if self.formant_bandwidth_hz <= 0 or self.harmonics < 1:
            raise ValueError("bandwidth and harmonics must be positive")

def _formant_gain(frequency: float, formants: tuple[int, int, int], bandwidth: float) -> float:
    # Gaussian spectral peaks approximate the resonances of a vocal tract.
    return sum(math.exp(-0.5 * ((frequency - center) / bandwidth) ** 2)
               for center in formants)

def synthesize_vowel(symbol: str, config: VoiceConfig = VoiceConfig()) -> list[float]:
    config.validate()
    if symbol not in VOWELS:
        raise ValueError(f"Unsupported Hindi vowel {symbol!r}; choose one of {', '.join(VOWELS)}")
    formants = VOWELS[symbol]["formants"]
    count = int(config.sample_rate * config.duration_seconds)
    samples = []
    for n in range(count):
        t = n / config.sample_rate
        # Gentle onset/offset prevents clicks; a subtle pitch contour adds life.
        edge = min(1.0, t / 0.035, (config.duration_seconds - t) / 0.055)
        envelope = max(0.0, edge) ** 0.65
        pitch = config.male_pitch_hz * (1.0 + 0.012 * math.sin(2 * math.pi * 3.1 * t))
        phase = 2.0 * math.pi * pitch * t
        value = 0.0
        for harmonic in range(1, config.harmonics + 1):
            frequency = harmonic * pitch
            if frequency >= config.sample_rate / 2:
                break
            spectral = _formant_gain(frequency, formants, config.formant_bandwidth_hz)
            value += (spectral / harmonic) * math.sin(phase * harmonic)
        samples.append(value * envelope)
    return normalize(samples)

def write_wav(path: str | Path, samples: list[float], sample_rate: int = 24000) -> None:
    if sample_rate < 8000:
        raise ValueError("sample_rate must be at least 8000")
    pcm = bytearray()
    for value in samples:
        clipped = max(-1.0, min(1.0, value))
        pcm.extend(struct.pack("<h", int(clipped * 32767)))
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(target), "wb") as output:
        output.setnchannels(1)
        output.setsampwidth(2)
        output.setframerate(sample_rate)
        output.writeframes(pcm)

def synthesize_demo(output_dir: str | Path = "voice_demo", config: VoiceConfig = VoiceConfig()) -> list[Path]:
    destination = Path(output_dir)
    written = []
    for symbol in VOWELS:
        path = destination / f"hindi_vowel_{ord(symbol):04x}.wav"
        write_wav(path, synthesize_vowel(symbol, config), config.sample_rate)
        written.append(path)
    return written
