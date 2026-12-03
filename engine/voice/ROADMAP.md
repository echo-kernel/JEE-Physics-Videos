# Voice Engine build plan

## Milestone 1 — DSP vowel source
Completed as a prototype: controllable male-range harmonic source, broad formant peaks and WAV output. It is intentionally synthetic.

## Milestone 2 — Hindi text front end
Initial Devanagari mappings and orthographic akshara grouping now exist in `phonemes.py`. Inherent schwa is represented explicitly; schwa deletion, borrowed words, dialect variation, stress and many pronunciation exceptions are not solved.

## Milestone 3 — Speech units
Build consonant excitation/noise sources, nasal and aspiration handling, diphthong transitions, coarticulation and duration models. Validate with native Hindi listeners and permitted reference recordings.

## Milestone 4 — Natural speech model
A frequency/formant synthesizer alone will not reach natural teacher narration. Evaluate an original acoustic model + vocoder trained on properly licensed, consented Hindi male speech. Keep the speaker identity original and do not imitate a real individual.

## Milestone 5 — Production integration
Add chunking, deterministic timing, WAV/PCM output, caching, interruption-safe generation and a voice-quality gate. Piper remains fallback until blind listening tests show the custom engine is intelligible and natural enough.
