import asyncio
import json
import subprocess
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "media" / "narration"
OUT.mkdir(parents=True, exist_ok=True)
DATA = json.loads((ROOT / "narration.json").read_text(encoding="utf-8"))
VOICE = DATA["voice"]

async def main():
    durations = {}
    for key, text in DATA["sections"].items():
        target = OUT / f"{key}.mp3"
        print(f"Generating Indian English narration: {key}")
        communicate = edge_tts.Communicate(text=text, voice=VOICE, rate="-4%", volume="+0%")
        await communicate.save(str(target))
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", str(target)],
            check=True, capture_output=True, text=True
        )
        durations[key] = float(result.stdout.strip())
    (OUT / "durations.json").write_text(json.dumps(durations, indent=2), encoding="utf-8")
    print("Narration ready:", durations)

if __name__ == "__main__":
    asyncio.run(main())
