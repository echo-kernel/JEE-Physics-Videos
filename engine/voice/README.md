# CurioMotion Voice Lab — Hindi Male Voice

## Current implementation

This first milestone is a dependency-free DSP research baseline:
- male-range fundamental pitch control (default 118 Hz);
- harmonic source generation;
- broad formant shaping using an initial Hindi vowel reference table;
- onset/offset envelopes and WAV export;
- isolated vowel demo generation.

Run from the repository root:

```bash
python -m engine.voice.demo --out voice_demo
```

The output is a set of isolated synthesized vowel sounds, not words or natural conversational speech. It will sound synthetic. This is expected at this stage.

## What is required for natural Hindi speech

A convincing voice requires far more than choosing a frequency. We need:
1. A Hindi phoneme inventory including consonants, vowels, aspiration, nasalization and syllable structure.
2. A grapheme-to-phoneme front end for Devanagari text.
3. Duration, stress, intonation and coarticulation modelling.
4. A speech-generation model and vocoder trained on clean, licensed Hindi speech recordings.
5. Evaluation by native Hindi listeners for pronunciation, naturalness and intelligibility.

The formant table is only an initial approximation. It must be calibrated with recordings from consenting speakers. No real person's voice is cloned or imitated by this code.

## Roadmap

- [x] Harmonic source and formant-shaped vowel baseline.
- [x] Male fundamental-frequency control.
- [x] WAV export and demo CLI.
- [ ] Unit tests and spectral/quality measurements.
- [ ] Hindi consonant and syllable model.
- [ ] Text-to-phoneme conversion.
- [ ] Prosody and coarticulation.
- [ ] Neural acoustic model and vocoder trained on permitted Hindi data.
- [ ] Listening evaluation and integration with CurioMotion scene timing.

Keep Piper available as the production fallback until this engine passes quality tests.

## Hindi text front end

The next milestone adds an initial Devanagari-to-IPA mapping and orthographic akshara grouping. Inspect a text sample without generating audio:

```python
from engine.voice import analyze_hindi_text
analysis = analyze_hindi_text("नमस्ते")
print(analysis.aksharas)
print(analysis.phonemes)
```

This is a deliberately conservative baseline. It leaves inherent schwa visible and does not yet perform schwa deletion, full consonant allophones, loanword handling or natural prosody. It is not yet connected to a complete sentence audio renderer.
