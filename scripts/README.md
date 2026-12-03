# Rendering scripts

- `generate_voice.py` prepares narration for a video. It copies the committed pre-rendered audio from `voice/prerendered/` into `media/narration/` and writes `durations.json`. With `--prerender` (on a GPU) it creates the audio first.
- `audition_voice.py` creates six candidate voices and locks the one you choose. See `voice/README.md`.
- `voice_engine.py` is the shared Indic Parler-TTS code.
- The Manim scene reads the MP3 files and their durations from `media/narration/`.
