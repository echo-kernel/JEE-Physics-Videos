"""Connected-phoneme speech prototype for CurioMotion Voice Lab.

The renderer combines vowel formant tones with simple voiced/noisy consonant
excitation. It is an experimental synthesizer, not production-quality TTS.
"""
from __future__ import annotations
import math
from dataclasses import replace
from .dsp import normalize
from .frontend import analyze_hindi_text
from .hindi_inventory import VOWELS
from .synth import VoiceConfig, synthesize_vowel

IPA_TO_VOWEL = {
    "ə":"अ", "aː":"आ", "ɪ":"इ", "iː":"ई", "ʊ":"उ", "uː":"ऊ",
    "eː":"ए", "ɛː":"ऐ", "oː":"ओ", "ɔː":"औ",
}
VOICED = {"ɡ", "ɡʱ", "d͡ʒ", "d͡ʒʱ", "ɖ", "ɖʱ", "d̪", "d̪ʱ", "b", "bʱ", "m", "n", "ŋ", "ɲ", "ɳ", "j", "ɾ", "l", "ʋ", "ɦ", "ɣ", "z", "ɽ", "ɽʱ"}
FRICATIVES = {"s", "ʃ", "ʂ", "x", "f", "z", "ɣ", "ɦ"}
NASALS = {"m", "n", "ŋ", "ɲ", "ɳ"}
APPROXIMANTS = {"j", "ɾ", "l", "ʋ", "ɽ"}
STOPS = {"k", "kʰ", "ɡ", "ɡʱ", "t͡ʃ", "t͡ʃʰ", "d͡ʒ", "d͡ʒʱ", "ʈ", "ʈʰ", "ɖ", "ɖʱ", "t̪", "t̪ʰ", "d̪", "d̪ʱ", "p", "pʰ", "b", "bʱ", "q"}

def _noise(count: int, seed: int) -> list[float]:
    # Fixed LCG seed keeps identical text renders deterministic.
    state = seed & 0x7fffffff
    out = []
    for _ in range(count):
        state = (1103515245 * state + 12345) & 0x7fffffff
        out.append((state / 1073741824.0) - 1.0)
    return out

def _smooth(samples: list[float], sample_rate: int, cutoff: float, highpass: bool = False) -> list[float]:
    alpha = 1.0 - math.exp(-2.0 * math.pi * cutoff / sample_rate)
    low, result = 0.0, []
    for value in samples:
        low += alpha * (value - low)
        result.append(value - low if highpass else low)
    return result

def _voiced_consonant(phone: str, config: VoiceConfig, duration: float) -> list[float]:
    count = max(1, int(config.sample_rate * duration))
    noise = _noise(count, sum(ord(c) for c in phone) + 73)
    if phone in NASALS:
        noise = _smooth(noise, config.sample_rate, 850.0)
        formant = 0.24
    elif phone in APPROXIMANTS:
        noise = _smooth(noise, config.sample_rate, 1800.0)
        formant = 0.16
    else:
        noise = _smooth(noise, config.sample_rate, 2600.0, highpass=True)
        formant = 0.20
    out = []
    for i, sample in enumerate(noise):
        t = i / config.sample_rate
        envelope = min(1.0, i / max(1, int(0.008 * config.sample_rate)),
                       (count - 1 - i) / max(1, int(0.012 * config.sample_rate)))
        buzz = math.sin(2 * math.pi * config.male_pitch_hz * t)
        out.append(envelope * (formant * sample + (0.20 * buzz if phone in VOICED else 0.0)))
    return out

def _fricative(phone: str, config: VoiceConfig, duration: float) -> list[float]:
    count = max(1, int(config.sample_rate * duration))
    raw = _noise(count, sum(ord(c) for c in phone) + 191)
    cutoff = 3500.0 if phone in {"s", "ʃ", "ʂ"} else 2200.0
    filtered = _smooth(raw, config.sample_rate, cutoff, highpass=True)
    return [x * 0.30 * min(1.0, i / max(1, int(.006 * config.sample_rate)),
                            (count - 1 - i) / max(1, int(.01 * config.sample_rate)))
            for i, x in enumerate(filtered)]

def _stop(phone: str, config: VoiceConfig, duration: float) -> list[float]:
    count = max(1, int(config.sample_rate * duration))
    closure = int(count * 0.62)
    samples = [0.0] * closure
    burst_count = count - closure
    seed = sum(ord(c) for c in phone) + 317
    burst = _noise(burst_count, seed)
    aspiration = "ʰ" in phone
    for i, value in enumerate(burst):
        t = i / config.sample_rate
        decay = math.exp(-t * (24.0 if aspiration else 65.0))
        voiced = 0.08 * math.sin(2 * math.pi * config.male_pitch_hz * t) if phone in VOICED else 0.0
        samples.append(decay * (0.28 * value + voiced))
    if aspiration:
        samples.extend(_fricative("h", config, 0.035))
    return samples

def synthesize_phoneme(phone: str, config: VoiceConfig = VoiceConfig()) -> list[float]:
    config.validate()
    if phone in IPA_TO_VOWEL:
        return synthesize_vowel(IPA_TO_VOWEL[phone], replace(config, duration_seconds=min(config.duration_seconds, 0.18)))
    if phone in {"<pause>", "<short_pause>"}:
        duration = 0.24 if phone == "<pause>" else 0.11
        return [0.0] * int(config.sample_rate * duration)
    if phone in STOPS:
        return _stop(phone, config, 0.075 if "ʰ" not in phone else 0.105)
    if phone in FRICATIVES:
        return _fricative(phone, config, 0.11)
    if phone in VOICED:
        return _voiced_consonant(phone, config, 0.075)
    if phone == "̃":
        # Nasalization marker is handled by a short nasal resonance tail.
        count = int(config.sample_rate * 0.035)
        raw = _smooth(_noise(count, 811), config.sample_rate, 700.0)
        return [x * 0.12 for x in raw]
    raise ValueError(f"No synthesis unit for phoneme {phone!r}")

def synthesize_phonemes(phonemes: list[str] | tuple[str, ...],
                        config: VoiceConfig = VoiceConfig(),
                        inter_phone_gap_seconds: float = 0.012) -> list[float]:
    config.validate()
    if inter_phone_gap_seconds < 0 or inter_phone_gap_seconds > 0.2:
        raise ValueError("inter_phone_gap_seconds must be in [0, 0.2]")
    output: list[float] = []
    gap = [0.0] * int(config.sample_rate * inter_phone_gap_seconds)
    for phone in phonemes:
        unit = synthesize_phoneme(phone, config)
        output.extend(unit)
        if phone not in {"<pause>", "<short_pause>"}:
            output.extend(gap)
    return normalize(output, peak=0.82)

def synthesize_hindi(text: str, config: VoiceConfig = VoiceConfig()) -> list[float]:
    analysis = analyze_hindi_text(text)
    return synthesize_phonemes(analysis.phonemes, config)

def render_hindi_wav(text: str, path: str, config: VoiceConfig = VoiceConfig()) -> str:
    from .synth import write_wav
    write_wav(path, synthesize_hindi(text, config), config.sample_rate)
    return path
