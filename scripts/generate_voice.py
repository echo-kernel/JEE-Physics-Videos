import asyncio
import json
import subprocess
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "media" / "narration"
VOICE_DIR = ROOT / "media" / "voices"
OUT.mkdir(parents=True, exist_ok=True)
DATA = json.loads((ROOT / "narration.json").read_text(encoding="utf-8"))

# Piper runs locally on the GitHub runner, so narration does not depend on
# Microsoft's streaming TTS endpoint being reachable.
PIPER_VOICES = {
    "Aarav": VOICE_DIR / "en_US-ryan-high.onnx",
    "Vihaan": VOICE_DIR / "en_US-lessac-medium.onnx",
}
EDGE_RETRIES = 2


def synthesize_piper(text, target, speaker):
    model = PIPER_VOICES.get(speaker, PIPER_VOICES["Aarav"])
    wav_target = target.with_suffix(".wav")
    subprocess.run(
        ["piper", "--model", str(model), "--output_file", str(wav_target)],
        input=text,
        text=True,
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(wav_target), "-codec:a", "libmp3lame",
         "-q:a", "3", str(target)],
        check=True,
        capture_output=True,
    )
    wav_target.unlink(missing_ok=True)
    if not target.exists() or target.stat().st_size < 1000:
        raise RuntimeError(f"Piper produced an empty audio file for {speaker}")


async def synthesize_edge(text, target, voices):
    last_error = None
    for voice in voices:
        for attempt in range(1, EDGE_RETRIES + 1):
            try:
                communicate = edge_tts.Communicate(
                    text=text, voice=voice, rate="-4%", volume="+0%"
                )
                await communicate.save(str(target))
                if target.exists() and target.stat().st_size > 1000:
                    return voice
                raise RuntimeError("Edge TTS returned an empty audio file")
            except Exception as exc:
                last_error = exc
                target.unlink(missing_ok=True)
                print(f"Edge voice {voice} attempt {attempt}/{EDGE_RETRIES} failed: {exc}")
    raise RuntimeError("Piper and all Edge TTS fallbacks failed") from last_error


async def main():
    durations = {}
    used_voices = {}
    section_speakers = DATA.get("section_speakers", {})
    profiles = DATA.get("voice_profiles", {})
    for key, text in DATA["sections"].items():
        speaker = section_speakers.get(key, "Aarav")
        target = OUT / f"{key}.mp3"
        print(f"Generating narration: {key} (speaker={speaker})")
        try:
            synthesize_piper(text, target, speaker)
            used_voices[key] = f"Piper/{speaker}"
        except Exception as piper_error:
            print(f"Local Piper failed for {key}: {piper_error}. Trying Edge TTS.")
            profile = profiles.get(speaker, {})
            candidates = [profile.get("voice", DATA.get("voice", "en-IN-ArjunNeural")),
                          *profile.get("fallbacks", DATA.get("fallback_voices", []))]
            used_voices[key] = await synthesize_edge(text, target, candidates)

        result = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", str(target)],
            check=True, capture_output=True, text=True
        )
        durations[key] = float(result.stdout.strip())

    (OUT / "durations.json").write_text(json.dumps(durations, indent=2), encoding="utf-8")
    (OUT / "used_voices.json").write_text(json.dumps(used_voices, indent=2), encoding="utf-8")
    print("Narration ready:", durations)
    print("Voices used:", used_voices)


if __name__ == "__main__":
    asyncio.run(main())
