"""Generate isolated Hindi vowel WAVs for listening to the DSP baseline."""
from __future__ import annotations
import argparse
from .synth import VoiceConfig, synthesize_demo

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="voice_demo")
    parser.add_argument("--pitch", type=float, default=118.0, help="male fundamental frequency in Hz")
    args = parser.parse_args()
    config = VoiceConfig(male_pitch_hz=args.pitch)
    for path in synthesize_demo(args.out, config):
        print(path)

if __name__ == "__main__":
    main()
