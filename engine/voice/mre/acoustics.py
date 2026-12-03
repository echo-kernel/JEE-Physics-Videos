"""Gesture-conditioned acoustic research renderer; not a validated speech synthesizer."""
from __future__ import annotations
import math
from typing import Iterable
from .gestures import GestureSample

def _coeff(f: float, bw: float, sr: int) -> tuple[float, float]:
    r = math.exp(-math.pi * bw / sr)
    a = 2.0 * r * math.cos(2.0 * math.pi * f / sr)
    return a, -(r * r)

def render_gesture_audio(samples: Iterable[GestureSample], sample_rate: int = 16000,
                         f0_hz: float = 120.0, seed: int = 7) -> list[float]:
    """Render pulse excitation through three gesture-controlled resonators.

    This is a transparent experimental baseline. Hand-authored mappings are
    not measured anatomy; intelligibility and naturalness are unproven.
    """
    frames = list(samples)
    if not frames:
        raise ValueError("samples must contain at least one gesture frame")
    if not 8000 <= sample_rate <= 48000:
        raise ValueError("sample_rate must be between 8000 and 48000 Hz")
    if not math.isfinite(f0_hz) or not 60 <= f0_hz <= 300:
        raise ValueError("f0_hz must be finite and between 60 and 300 Hz")
    if any(len(x.state) != 7 or any(not math.isfinite(v) or not 0 <= v <= 1 for v in x.state) for x in frames):
        raise ValueError("each frame must contain seven finite [0, 1] controls")
    if any(frames[i].time >= frames[i+1].time for i in range(len(frames)-1)):
        raise ValueError("frame times must be strictly increasing")
    sr = sample_rate
    dt = 1.0 / sr
    duration = frames[-1].time + (frames[1].time-frames[0].time if len(frames)>1 else 0.01)
    count = max(1, math.ceil(duration * sr))
    phase, rng, idx = 0.0, seed & 0xFFFFFFFF, 0
    states = [[0.0, 0.0] for _ in range(3)]
    result = []
    for n in range(count):
        t = n * dt
        while idx + 1 < len(frames)-1 and frames[idx+1].time < t:
            idx += 1
        a, b = frames[idx], frames[min(idx+1, len(frames)-1)]
        q = min(1.0, max(0.0, (t-a.time)/max(1e-9, b.time-a.time)))
        c = [u+(v-u)*q for u,v in zip(a.state,b.state)]
        jaw, tongue_h, tongue_f, lip_round, lip_open, velum, voice = c
        phase = (phase + f0_hz*dt) % 1.0
        pulse = (1.0-2.0*phase) if phase < 0.18 else -0.18*(1.0-(phase-0.18)/0.82)
        rng = (1664525*rng + 1013904223) & 0xFFFFFFFF
        noise = rng / 2147483647.5 - 1.0
        excitation = pulse*voice + noise*(0.10 + 0.35*(1.0-voice) + 0.08*velum)
        formants = (
            min(950.0,max(220.0,260+650*jaw-180*tongue_h)),
            min(2600.0,max(650.0,750+1450*tongue_f-280*lip_round)),
            min(3400.0,max(1800.0,2500+300*lip_open-180*lip_round)),
        )
        mixed = 0.0
        for k,(f,bw) in enumerate(zip(formants,(90.0,130.0,180.0))):
            a1,a2 = _coeff(f,bw,sr)
            y = excitation + a1*states[k][0] + a2*states[k][1]
            states[k][1],states[k][0] = states[k][0],y
            mixed += y/(k+1)
        radiation = 0.12 + 0.55*lip_open + 0.33*jaw
        result.append(max(-1.0,min(1.0,mixed*radiation*0.12)))
    return result
