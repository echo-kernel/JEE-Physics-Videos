import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "media" / "narration"
VOICE_DIR = ROOT / "media" / "voices"
OUT.mkdir(parents=True, exist_ok=True)
DATA_FILE = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "narration.json"
if not DATA_FILE.is_absolute():
    DATA_FILE = ROOT / DATA_FILE
DATA = json.loads(DATA_FILE.read_text(encoding="utf-8"))

PIPER_VOICES = {
    "Aarav": VOICE_DIR / "en_US-ryan-high.onnx",
    "Vihaan": VOICE_DIR / "en_US-lessac-medium.onnx",
}

def synthesize(text, target, speaker):
    model = PIPER_VOICES.get(speaker, PIPER_VOICES["Aarav"])
    wav_target = target.with_suffix(".wav")
    subprocess.run(
        [sys.executable, "-m", "piper", "-m", str(model), "-f", str(wav_target), "--", text],
        check=True, capture_output=True, text=True,
    )
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(wav_target), "-codec:a", "libmp3lame", "-q:a", "3", str(target)],
        check=True, capture_output=True,
    )
    wav_target.unlink(missing_ok=True)
    if not target.exists() or target.stat().st_size < 1000:
        raise RuntimeError(f"Piper produced an empty audio file for {speaker}")
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(target)],
        check=True, capture_output=True, text=True
    )
    return float(result.stdout.strip())

def main():
    durations, used_voices = {}, {}
    speakers = DATA.get("section_speakers", {})
    for key, narration in DATA["sections"].items():
        speaker = speakers.get(key, "Aarav")
        target = OUT / f"{key}.mp3"
        print(f"Generating offline Piper narration: {key} ({speaker})")
        durations[key] = synthesize(narration, target, speaker)
        used_voices[key] = f"Piper/{speaker}"
    (OUT / "durations.json").write_text(json.dumps(durations, indent=2), encoding="utf-8")
    (OUT / "used_voices.json").write_text(json.dumps(used_voices, indent=2), encoding="utf-8")
    print("Offline narration ready:", durations)

if __name__ == "__main__":
    main()
