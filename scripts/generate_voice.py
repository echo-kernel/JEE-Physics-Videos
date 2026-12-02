import asyncio
import json
import subprocess
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "media" / "narration"
OUT.mkdir(parents=True, exist_ok=True)
DATA = json.loads((ROOT / "narration.json").read_text(encoding="utf-8"))

# Retry transient Edge TTS disconnects, then try the configured fallback voices.
RETRIES_PER_VOICE = 3
RETRY_DELAY_SECONDS = 3


async def synthesize(text, target, voice):
    last_error = None
    for attempt in range(1, RETRIES_PER_VOICE + 1):
        try:
            communicate = edge_tts.Communicate(
                text=text,
                voice=voice,
                rate="-4%",
                volume="+0%",
            )
            await communicate.save(str(target))
            if target.exists() and target.stat().st_size > 1000:
                return
            raise RuntimeError("TTS returned an empty or incomplete audio file")
        except Exception as exc:
            last_error = exc
            if target.exists():
                target.unlink()
            print(f"Voice {voice} attempt {attempt}/{RETRIES_PER_VOICE} failed: {exc}")
            if attempt < RETRIES_PER_VOICE:
                await asyncio.sleep(RETRY_DELAY_SECONDS * attempt)
    raise RuntimeError(f"Voice {voice} failed after {RETRIES_PER_VOICE} attempts") from last_error


async def main():
    durations = {}
    used_voices = {}
    profiles = DATA.get("voice_profiles", {})
    section_speakers = DATA.get("section_speakers", {})
    default_voice = DATA.get("voice", "en-IN-ArjunNeural")

    for key, text in DATA["sections"].items():
        speaker = section_speakers.get(key)
        profile = profiles.get(speaker, {})
        primary = profile.get("voice", default_voice)
        fallbacks = profile.get("fallbacks", DATA.get("fallback_voices", []))
        candidates = list(dict.fromkeys([primary, *fallbacks]))
        target = OUT / f"{key}.mp3"
        print(f"Generating narration: {key} (speaker={speaker or 'default'})")

        last_error = None
        for voice in candidates:
            try:
                await synthesize(text, target, voice)
                used_voices[key] = voice
                break
            except Exception as exc:
                last_error = exc
                print(f"Switching to next configured voice after {voice} failed.")
        else:
            raise RuntimeError(
                f"All configured voices failed for section '{key}'. "
                "Check Edge TTS availability or edit narration.json voice options."
            ) from last_error

        result = subprocess.run(
            [
                "ffprobe", "-v", "error", "-show_entries", "format=duration",
                "-of", "default=noprint_wrappers=1:nokey=1", str(target)
            ],
            check=True, capture_output=True, text=True
        )
        durations[key] = float(result.stdout.strip())

    (OUT / "durations.json").write_text(json.dumps(durations, indent=2), encoding="utf-8")
    (OUT / "used_voices.json").write_text(json.dumps(used_voices, indent=2), encoding="utf-8")
    print("Narration ready:", durations)
    print("Voices used:", used_voices)


if __name__ == "__main__":
    asyncio.run(main())
