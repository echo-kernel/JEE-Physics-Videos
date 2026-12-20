#!/usr/bin/env python3
"""Create an isolated Popsci film workspace from the pinned submodule."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
ENGINE = ROOT / "vendor" / "popsci-3d-explainer" / "skills" / "popsci-3d-explainer"
DEST = ROOT / "dams" / "popsci-pilot" / "film"

def main():
    if not (ENGINE / "new_film.py").is_file():
        raise SystemExit("Pinned Popsci submodule is missing. Run: git submodule update --init --recursive")
    if DEST.exists() and any(DEST.iterdir()):
        raise SystemExit(f"Refusing to overwrite non-empty pilot directory: {DEST}")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, str(ENGINE / "new_film.py"), str(DEST), "How a Dam Works"], check=True)
    print(f"Created isolated film workspace: {DEST}")
    print("Next: adapt scenes.py and bl_shots.py for the dam; do not launch a full render yet.")

if __name__ == "__main__":
    main()
