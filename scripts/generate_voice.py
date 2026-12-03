"""Narration for CurioMotion videos, using the project's locked synthetic voice.

Two modes:

1. NORMAL (what GitHub Actions runs):
       python scripts/generate_voice.py narration_motion_basics.json
   Uses the pre-rendered audio in voice/prerendered/<narration file name>/
   and writes media/narration/<section>.mp3 + durations.json. No AI model is
   loaded, so it takes seconds.

2. PRERENDER (run once on a free GPU such as Google Colab, see voice/README.md):
       python scripts/generate_voice.py narration_motion_basics.json --prerender
   Generates the audio with Indic Parler-TTS into voice/prerendered/.
   Only sections whose text or voice changed are regenerated (--force = all).

The voice must be locked first ("locked": true in voice/voice_config.json).
"""

import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import voice_engine

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "media" / "narration"
PRERENDERED = ROOT / "voice" / "prerendered"
OUT.mkdir(parents=True, exist_ok=True)

ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
PRERENDER = "--prerender" in sys.argv
FORCE = "--force" in sys.argv
ARG_NAME = ARGS[0] if ARGS else "narration.json"
DATA_FILE = Path(ARG_NAME)
if not DATA_FILE.is_absolute():
    DATA_FILE = ROOT / DATA_FILE
DATA = json.loads(DATA_FILE.read_text(encoding="utf-8"))
PRE_DIR = PRERENDERED / DATA_FILE.stem
MANIFEST = PRE_DIR / "manifest.json"


def fingerprint(text, cfg):
    raw = f"{text}\n{cfg['description']}\n{cfg['seed']}\n{voice_engine.MODEL_NAME}"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


def to_mp3(wav_path, mp3_path):
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(wav_path),
         "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
         "-codec:a", "libmp3lame", "-q:a", "3", str(mp3_path)],
        check=True, capture_output=True,
    )


def duration_of(path):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        check=True, capture_output=True, text=True,
    )
    return float(result.stdout.strip())


def main():
    cfg = voice_engine.load_config()
    if not cfg.get("locked") and os.environ.get("ALLOW_UNLOCKED_VOICE") != "1":
        raise SystemExit(
            "The voice in voice/voice_config.json is not locked yet.\n"
            "Audition the candidates, pick one, and set \"locked\": true "
            "(steps in voice/README.md). This stops videos being published "
            "with a voice nobody has listened to."
        )

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {}
    engine = None
    durations, used_voices = {}, {}

    for key, text in DATA["sections"].items():
        pre = PRE_DIR / f"{key}.mp3"
        want = fingerprint(text, cfg)
        fresh = pre.exists() and manifest.get(key) == want

        if PRERENDER and (FORCE or not fresh):
            import soundfile as sf

            PRE_DIR.mkdir(parents=True, exist_ok=True)
            if engine is None:
                engine = voice_engine.VoiceEngine()
            print(f"Generating voice for section: {key}", flush=True)
            audio = engine.speak_section(text, cfg["description"], cfg["seed"])
            wav = pre.with_suffix(".wav")
            sf.write(str(wav), audio, engine.sample_rate)
            to_mp3(wav, pre)
            wav.unlink(missing_ok=True)
            manifest[key] = want
            MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
            fresh = True

        if not fresh:
            raise SystemExit(
                f"No up-to-date pre-rendered audio for section '{key}' "
                f"({pre.relative_to(ROOT)}).\n"
                f"Generate it on a GPU with:\n"
                f"    python scripts/generate_voice.py {ARG_NAME} --prerender\n"
                f"and commit voice/prerendered/ (steps in voice/README.md)."
            )

        target = OUT / f"{key}.mp3"
        shutil.copyfile(pre, target)
        if target.stat().st_size < 1000:
            raise RuntimeError(f"Audio file is empty: {target}")
        durations[key] = duration_of(target)
        used_voices[key] = cfg["name"]

    (OUT / "durations.json").write_text(json.dumps(durations, indent=2), encoding="utf-8")
    (OUT / "used_voices.json").write_text(json.dumps(used_voices, indent=2), encoding="utf-8")
    print("Narration ready:", durations)


if __name__ == "__main__":
    main()
