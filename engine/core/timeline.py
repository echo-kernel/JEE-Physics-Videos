"""Deterministic timeline primitives for CurioMotion Engine (stdlib only)."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Callable, Iterable
import math

EASINGS: dict[str, Callable[[float], float]] = {
    "linear": lambda t: t,
    "smooth": lambda t: t * t * (3.0 - 2.0 * t),
    "ease_in": lambda t: t * t,
    "ease_out": lambda t: 1.0 - (1.0 - t) ** 2,
    "ease_in_out": lambda t: 0.5 - 0.5 * math.cos(math.pi * t),
}

@dataclass(frozen=True)
class Keyframe:
    time: float
    value: float
    easing: str = "smooth"

@dataclass(frozen=True)
class Track:
    name: str
    keyframes: tuple[Keyframe, ...]

    def sample(self, time: float) -> float:
        if not self.keyframes:
            raise ValueError(f"Track {self.name!r} has no keyframes")
        keys = sorted(self.keyframes, key=lambda k: k.time)
        if time <= keys[0].time:
            return keys[0].value
        if time >= keys[-1].time:
            return keys[-1].value
        for left, right in zip(keys, keys[1:]):
            if left.time <= time <= right.time:
                span = right.time - left.time
                if span <= 0:
                    raise ValueError("Keyframe times must be strictly increasing")
                progress = (time - left.time) / span
                easing = EASINGS.get(right.easing)
                if easing is None:
                    raise ValueError(f"Unknown easing: {right.easing}")
                p = easing(progress)
                return left.value + (right.value - left.value) * p
        return keys[-1].value

@dataclass(frozen=True)
class Timeline:
    fps: int
    duration: float

    def __post_init__(self) -> None:
        if self.fps <= 0 or self.duration <= 0:
            raise ValueError("fps and duration must be positive")

    @property
    def frame_count(self) -> int:
        return math.ceil(self.fps * self.duration)

    def frame_time(self, frame: int) -> float:
        if not 0 <= frame < self.frame_count:
            raise IndexError(frame)
        return frame / self.fps

    def times(self) -> Iterable[float]:
        for frame in range(self.frame_count):
            yield self.frame_time(frame)
