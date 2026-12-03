"""Minimal, validated scene model. Rendering backends consume this model."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any
from .timeline import Timeline, Track

@dataclass
class SceneObject:
    object_id: str
    kind: str
    properties: dict[str, Any] = field(default_factory=dict)
    tracks: dict[str, Track] = field(default_factory=dict)
    z_index: int = 0

    def state_at(self, time: float) -> dict[str, Any]:
        state = dict(self.properties)
        for name, track in self.tracks.items():
            state[name] = track.sample(time)
        return state

@dataclass
class Scene:
    name: str
    width: int
    height: int
    timeline: Timeline
    objects: list[SceneObject] = field(default_factory=list)
    background: str = "#101827"
    audio_cues: list[dict[str, Any]] = field(default_factory=list)

    def validate(self) -> None:
        if not self.name.strip():
            raise ValueError("Scene name cannot be empty")
        if self.width < 320 or self.height < 240:
            raise ValueError("Scene dimensions are too small")
        ids = [obj.object_id for obj in self.objects]
        if len(ids) != len(set(ids)):
            raise ValueError("Scene object IDs must be unique")
        supported = {"rectangle", "ellipse", "line", "text", "polyline"}
        for obj in self.objects:
            if obj.kind not in supported:
                raise ValueError(f"Unsupported 2D primitive: {obj.kind}")
            for track in obj.tracks.values():
                if any(b.time <= a.time for a, b in zip(track.keyframes, track.keyframes[1:])):
                    raise ValueError(f"Non-increasing keyframes in {obj.object_id}")
        if self.timeline.duration <= 0:
            raise ValueError("Scene duration must be positive")
