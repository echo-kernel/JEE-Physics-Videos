"""Continuous reaction-medium dynamics for the experimental MRE engine.

This is a research prototype, not a validated speech synthesizer. It does not
consume phoneme labels, recordings, vocal-tract models, or pretrained TTS.
"""
from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class ReactionIntent:
    """Abstract communicative timing controls; deliberately not phoneme labels."""
    activation: float = 0.72
    persistence: float = 0.58
    release: float = 0.42
    duration_seconds: float = 0.60

    def validate(self) -> None:
        for name in ("activation", "persistence", "release"):
            value = getattr(self, name)
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"{name} must be in [0, 1]")
        if not 0.08 <= self.duration_seconds <= 3.0:
            raise ValueError("duration_seconds must be in [0.08, 3.0]")


@dataclass(frozen=True)
class ReactionConfig:
    sample_rate: int = 16000
    cells: int = 28
    coupling: float = 0.035
    epsilon: float = 0.075
    recovery_a: float = 0.7
    recovery_b: float = 0.8
    drive_scale: float = 1.15
    output_mix: float = 0.85

    def validate(self) -> None:
        if not 8000 <= self.sample_rate <= 48000:
            raise ValueError("sample_rate must be in [8000, 48000]")
        if not 8 <= self.cells <= 128:
            raise ValueError("cells must be in [8, 128]")
        if not 0.0 <= self.coupling <= 0.2:
            raise ValueError("coupling must be in [0, 0.2]")
        if not 0.001 <= self.epsilon <= 0.5:
            raise ValueError("epsilon must be in [0.001, 0.5]")
        if self.drive_scale <= 0.0 or not 0.0 <= self.output_mix <= 1.0:
            raise ValueError("drive_scale must be positive and output_mix in [0, 1]")


def _laplacian(values: list[float], index: int) -> float:
    left = values[index - 1] if index else values[index]
    right = values[index + 1] if index + 1 < len(values) else values[index]
    return left - 2.0 * values[index] + right


def _derivatives(
    u: list[float],
    v: list[float],
    drive: list[float],
    config: ReactionConfig,
) -> tuple[list[float], list[float]]:
    du: list[float] = []
    dv: list[float] = []
    for i, value in enumerate(u):
        du.append(
            value - (value * value * value) / 3.0 - v[i]
            + config.coupling * _laplacian(u, i) + drive[i]
        )
        dv.append(config.epsilon * (value + config.recovery_a - config.recovery_b * v[i]))
    return du, dv


def generate_reaction_signal(
    intent: ReactionIntent = ReactionIntent(),
    config: ReactionConfig = ReactionConfig(),
) -> list[float]:
    """Run a deterministic coupled reaction medium and project its state to audio.

    The output is an experimental signal, not guaranteed to resemble speech.
    The spatial projection is fixed and contains no phoneme-specific templates.
    """
    intent.validate()
    config.validate()

    count = int(round(intent.duration_seconds * config.sample_rate))
    dt = 1.0 / config.sample_rate
    cells = config.cells
    u = [-1.0] * cells
    v = [-0.7] * cells
    output: list[float] = []

    # Fixed spatial readout: a decaying observation window over the medium.
    weights = [math.exp(-i / max(1.0, cells / 3.5)) for i in range(cells)]
    weight_sum = sum(weights)
    weights = [weight / weight_sum for weight in weights]

    onset_seconds = 0.018 + 0.035 * intent.activation
    release_start = intent.duration_seconds * (0.55 + 0.35 * intent.persistence)
    for sample_index in range(count):
        t = sample_index * dt
        if t < onset_seconds:
            temporal = intent.activation * (1.0 - t / onset_seconds)
        elif t < release_start:
            temporal = intent.persistence * 0.22
        else:
            progress = min(1.0, (t - release_start) / max(dt, intent.duration_seconds - release_start))
            temporal = intent.persistence * 0.22 * (1.0 - intent.release * progress)

        drive = [0.0] * cells
        # A spatially localised boundary stimulus initiates a reaction front.
        drive[0] = config.drive_scale * temporal

        k1_u, k1_v = _derivatives(u, v, drive, config)
        mid_u = [u[i] + 0.5 * dt * k1_u[i] for i in range(cells)]
        mid_v = [v[i] + 0.5 * dt * k1_v[i] for i in range(cells)]
        k2_u, k2_v = _derivatives(mid_u, mid_v, drive, config)
        u = [u[i] + dt * k2_u[i] for i in range(cells)]
        v = [v[i] + dt * k2_v[i] for i in range(cells)]

        observed = sum(weights[i] * u[i] for i in range(cells))
        output.append(observed)

    # Remove DC and scale conservatively. No spectral/formant shaping is applied.
    mean = sum(output) / len(output) if output else 0.0
    output = [value - mean for value in output]
    peak = max((abs(value) for value in output), default=0.0)
    if peak > 1e-12:
        scale = 0.88 / peak
        output = [max(-1.0, min(1.0, value * scale)) for value in output]
    return output
