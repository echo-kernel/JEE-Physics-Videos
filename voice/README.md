# Voice setup: Hindi male, energetic (one-time, about 30 minutes)

GitHub Actions has no GPU, so the voice is created once on a free Google Colab GPU. The audio is committed to the repo under `voice/prerendered/`, and every render workflow just reuses it. This keeps the voice identical in every video.

## 1. Audition and lock the voice (once)

1. Open <https://colab.research.google.com>, create a new notebook, then Runtime > Change runtime type > **T4 GPU**.
2. Run these cells:

```python
!git clone https://github.com/echo-kernel/JEE-Physics-Videos.git
%cd JEE-Physics-Videos
!pip install -r requirements-voice.txt
!python scripts/audition_voice.py
```

3. Listen to `media/audition/candidate_1.wav` to `candidate_6.wav` (click them in the Colab file browser). All six are male, energetic and different. Pick the one you like.
4. Lock it (example: candidate 3):

```python
!python scripts/audition_voice.py --lock 3
```

This writes your choice into `voice/voice_config.json` and sets `"locked": true`.

## 2. Pre-render the narration

```python
!python scripts/generate_voice.py narration_series_intro.json --prerender
!python scripts/generate_voice.py narration_motion_basics.json --prerender
!python scripts/generate_voice.py shorts/narration_solar_panels.json --prerender
```

Each command writes MP3 files to `voice/prerendered/<narration file name>/`. Only sections that are new or changed are generated.

## 3. Commit the result

Commit `voice/voice_config.json` and the whole `voice/prerendered/` folder to the repo (download the `voice` folder from Colab and use GitHub's "Add file > Upload files", or use git). Then run the workflows as usual.

## Adding a new lesson

Write the narration JSON, run the `--prerender` command for that file on Colab, and commit `voice/prerendered/`. Rendering fails with a clear message if audio is missing or out of date, so you cannot publish a video with stale narration.

## Rules that keep the voice consistent

- Never edit `description` or `seed` in `voice/voice_config.json` after videos are published. That changes the voice for every future video, and makes all existing audio stale.
- Always generate audio on the same kind of GPU (Colab T4). The same seed can sound slightly different on different hardware.
- Listen to every new section before publishing. If a science term or an English word is mispronounced, spell it phonetically in Devanagari in the narration text and prerender again.

## Notes

- The voice is created from a written description plus a random seed. It is not a clone of any person and not a stock named speaker.
- The model (`ai4bharat/indic-parler-tts`) was trained on recordings of real people, as all neural voice models are. Check its licence on the Hugging Face model card before commercial use.
- The same locked voice reads Hindi and English text. Check that the English lessons sound right to you; if not, use a different candidate or keep a separate locked voice for English.
