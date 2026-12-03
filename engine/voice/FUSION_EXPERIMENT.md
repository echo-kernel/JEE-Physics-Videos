# CurioMotion Voice Fusion — First Experiment

## What this prototype does

engine/voice/fusion.py combines two **consenting, licensed** recordings of the exact same Hindi sentence. It keeps recording A's timing and phase while blending in part of recording B's short-time spectral colour.

This is an audible signal-processing experiment only. It does **not** create a fully independent speaker identity, learn either person's voice, or speak new text. A result may sound phasey or artificial; that is expected from this first prototype.

## Prepare the two inputs

- Record the same short Hindi sentence twice, once by each consenting speaker.
- Use clean WAV files, quiet rooms, similar microphone distance, and natural speaking volume.
- Keep the wording and delivery as similar as possible.
- Use only recordings with explicit permission for this experiment and any intended model training.
- Do not use scraped videos, private recordings, or imitate a recognizable teacher or public figure without documented permission.

Suggested test sentence:

    नमस्कार! आज हम विज्ञान का एक रोचक सिद्धांत समझेंगे।

## Run

Install the voice dependencies:

    python -m pip install -r engine/voice/training/requirements.txt

From the repository root:

    python -m engine.voice.fusion --voice-a /path/a.wav --voice-b /path/b.wav --blend 0.35 --out /path/curiomotion_fusion.wav

Try --blend 0.20, 0.35, and 0.50 and compare the results. 0.0 is effectively A's spectrum; 1.0 uses B's spectrum while retaining A's phase/timing. The script rejects recordings with very different durations because this prototype is intended for the same spoken line.

## Next step toward a real original Hindi voice

After listening to this controlled experiment, define a target voice using non-identifying traits (for example: warm, clear, steady, medium-low pitch, classroom-teacher delivery). Then collect a properly licensed single-speaker Hindi corpus or commission a consenting speaker to record one. Train and evaluate a neural TTS model on that speaker's data. Do not simply combine multiple speakers' full recordings and expect a consistent new TTS identity.

No recording is included in the repository, and this change does not start training, render a video, or upload anything.