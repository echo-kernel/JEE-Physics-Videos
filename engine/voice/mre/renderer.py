"""WAV output for MRE reaction-medium experiments."""
from __future__ import annotations

import struct
import wave
from pathlib import Path

from .dynamics import ReactionConfig, ReactionIntent, generate_reaction_signal


def write_reaction_wav(
    path: str | Path,
    intent: ReactionIntent = ReactionIntent(),
    config: ReactionConfig = ReactionConfig(),
) -> Path:
    """Render one experimental reaction signal to mono 16-bit PCM WAV."""
    samples = generate_reaction_signal(intent, config)
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    pcm = bytearray()
    for sample in samples:
        clipped = max(-1.0, min(1.0, sample))
        pcm.extend(struct.pack("<h", int(round(clipped * 32767))))
    with wave.open(str(target), "wb") as output:
        output.setnchannels(1)
        output.setsampwidth(2)
        output.setframerate(config.sample_rate)
        output.writeframes(pcm)
    return target
