"""Audition new Hindi male energetic voices, then lock your favourite.

Run on a free GPU (Google Colab, see voice/README.md):
    python scripts/audition_voice.py            # makes media/audition/candidate_1..6.wav
    python scripts/audition_voice.py --lock 3   # writes your choice into voice/voice_config.json

None of the candidates is a clone of a person: each is a new voice created
from a written description plus a random seed.
"""

import json
import sys
from pathlib import Path

import voice_engine

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "media" / "audition"
CANDIDATES_FILE = OUT / "candidates.json"
BASE_SEED = 2000

SAMPLE_TEXT = (
    "नमस्ते दोस्तों! आज हम सीखेंगे कि गति और वेग में क्या फ़र्क़ होता है। "
    "तैयार हो जाइए, क्योंकि यह जेईई की सबसे ज़रूरी बातों में से एक है!"
)

STYLES = [
    "a confident, energetic and enthusiastic tone, medium pitch, like a passionate JEE physics teacher",
    "a deep, powerful and energetic tone, fast-paced but very clear, like a motivational teacher",
    "a bright, upbeat and lively tone, medium-high pitch, very expressive, like a popular science YouTuber",
    "a warm, friendly and energetic tone, moderately fast, expressive and animated",
    "a strong, authoritative and energetic tone with excellent clarity, like a star coaching-class teacher",
    "an excited, curious and animated tone, slightly fast, with lots of expression",
]


def build_description(style):
    return (
        f"A male speaker delivers a lesson in {style}. He has very clear "
        "pronunciation. The recording is very clean and close-mic, with no "
        "background noise and no echo."
    )


def audition():
    import soundfile as sf

    engine = voice_engine.VoiceEngine()
    OUT.mkdir(parents=True, exist_ok=True)
    candidates = []
    for number, style in enumerate(STYLES, start=1):
        seed = BASE_SEED + number
        description = build_description(style)
        print(f"Candidate {number}: {style}", flush=True)
        audio = engine.speak(SAMPLE_TEXT, description, seed)
        sf.write(str(OUT / f"candidate_{number}.wav"), audio, engine.sample_rate)
        candidates.append({"number": number, "style": style, "seed": seed, "description": description})
    CANDIDATES_FILE.write_text(json.dumps(candidates, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nListen to {OUT}/candidate_*.wav, then run:\n"
          "    python scripts/audition_voice.py --lock <number>")


def lock(number):
    if not CANDIDATES_FILE.exists():
        raise SystemExit("Run the audition first (no candidates found).")
    candidates = json.loads(CANDIDATES_FILE.read_text(encoding="utf-8"))
    chosen = next((c for c in candidates if c["number"] == number), None)
    if chosen is None:
        raise SystemExit(f"No candidate number {number}.")
    cfg = voice_engine.load_config()
    cfg["description"] = chosen["description"]
    cfg["seed"] = chosen["seed"]
    cfg["locked"] = True
    voice_engine.CONFIG_FILE.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Locked candidate {number} into {voice_engine.CONFIG_FILE}.")
    print("Commit voice/voice_config.json, then pre-render each narration file with --prerender.")


if __name__ == "__main__":
    if "--lock" in sys.argv:
        lock(int(sys.argv[sys.argv.index("--lock") + 1]))
    else:
        audition()
