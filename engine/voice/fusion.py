"""Experimental timbre fusion for two consenting, aligned voice recordings.

This is a signal-processing demo, not a TTS model or a voice clone. It keeps
speaker A's timing/phase while interpolating spectral magnitudes toward speaker
B. Inputs should say the exact same sentence, cleanly, with similar delivery.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import istft, resample_poly, stft
from math import gcd


def _mono_float(audio: np.ndarray) -> np.ndarray:
    if audio.ndim == 2:
        audio = audio.mean(axis=1)
    audio = np.asarray(audio, dtype=np.float32)
    if audio.size == 0 or not np.isfinite(audio).all():
        raise ValueError("Audio must be non-empty and contain only finite samples.")
    peak = float(np.max(np.abs(audio)))
    if peak > 1.0:
        audio = audio / peak
    return audio


def _resample(audio: np.ndarray, source_rate: int, target_rate: int) -> np.ndarray:
    if source_rate == target_rate:
        return audio
    common = gcd(source_rate, target_rate)
    return resample_poly(audio, target_rate // common, source_rate // common).astype(np.float32)


def fuse_recordings(
    voice_a: np.ndarray,
    rate_a: int,
    voice_b: np.ndarray,
    rate_b: int,
    *,
    blend: float = 0.35,
    n_fft: int = 1024,
    hop_length: int = 256,
) -> tuple[np.ndarray, int]:
    """Blend spectral colour of B into A; blend=0 is A, blend=1 is B's spectrum."""
    if not 0.0 <= blend <= 1.0:
        raise ValueError("blend must be between 0.0 and 1.0")
    if rate_a <= 0 or rate_b <= 0:
        raise ValueError("Sample rates must be positive.")

    a = _mono_float(voice_a)
    b = _resample(_mono_float(voice_b), rate_b, rate_a)

    # This first experiment requires the same spoken line. A light duration
    # alignment is allowed; large differences usually mean different content.
    ratio = len(a) / max(1, len(b))
    if not 0.80 <= ratio <= 1.25:
        raise ValueError(
            "Recordings differ too much in duration. Use the same sentence "
            "with similar pacing for this prototype."
        )
    if len(a) != len(b):
        old_positions = np.linspace(0.0, 1.0, num=len(b), endpoint=True)
        new_positions = np.linspace(0.0, 1.0, num=len(a), endpoint=True)
        b = np.interp(new_positions, old_positions, b).astype(np.float32)

    noverlap = n_fft - hop_length
    _, times, za = stft(a, fs=rate_a, nperseg=n_fft, noverlap=noverlap,
                        nfft=n_fft, boundary="zeros", padded=True)
    _, _, zb = stft(b, fs=rate_a, nperseg=n_fft, noverlap=noverlap,
                    nfft=n_fft, boundary="zeros", padded=True)

    magnitude = (1.0 - blend) * np.abs(za) + blend * np.abs(zb)
    hybrid = magnitude * np.exp(1j * np.angle(za))
    _, output = istft(hybrid, fs=rate_a, nperseg=n_fft, noverlap=noverlap,
                      nfft=n_fft, input_onesided=True, boundary=True)
    output = np.asarray(output[: len(a)], dtype=np.float32)

    peak = float(np.max(np.abs(output))) if output.size else 0.0
    if peak > 0.0:
        output = 0.92 * output / peak
    return output, rate_a


def main() -> None:
    parser = argparse.ArgumentParser(description="Create an experimental CurioMotion voice-timbre blend.")
    parser.add_argument("--voice-a", required=True, help="First clean WAV recording")
    parser.add_argument("--voice-b", required=True, help="Second clean WAV recording of the same sentence")
    parser.add_argument("--out", default="curiomotion_fusion.wav", help="Output WAV path")
    parser.add_argument("--blend", type=float, default=0.35, help="Contribution of B's spectral colour (0..1)")
    args = parser.parse_args()

    a, rate_a = sf.read(args.voice_a, dtype="float32", always_2d=True)
    b, rate_b = sf.read(args.voice_b, dtype="float32", always_2d=True)
    fused, output_rate = fuse_recordings(a, rate_a, b, rate_b, blend=args.blend)
    destination = Path(args.out)
    destination.parent.mkdir(parents=True, exist_ok=True)
    sf.write(destination, fused, output_rate, subtype="PCM_16")
    print(f"Saved {destination} ({len(fused) / output_rate:.2f}s, {output_rate} Hz)")


if __name__ == "__main__":
    main()
