# CurioMotion Voice Engine v0.2 — first implementation milestone

## Goal

Build a Hindi-first speech research engine that can eventually generate connected
sentences with a consistent original male voice. The current MRE reaction signal
is not speech and is not being relabelled as speech.

## Architecture under investigation

1. **Text structure:** segment Devanagari into written aksharas while preserving
   conjunct clusters, vowel signs, modifiers, word boundaries, and punctuation.
2. **Gesture planning:** convert the written units and context into overlapping,
   time-varying articulatory gestures. This is a research layer; it must not
   become a lookup table of prerecorded letter sounds.
3. **Continuous vocal dynamics:** evolve coupled articulator and airflow states
   over time rather than concatenating isolated audio clips.
4. **Acoustic radiation:** derive the sound from the evolving physical state.
5. **Feedback and evaluation:** compare listener judgements and speech-recognition
   results against non-speech controls. Naturalness and word identity are separate
   pass criteria.

This is an experimental architecture, not a claim of scientific novelty. Gesture-
based and physical speech synthesis have prior art. Any claimed contribution
must be demonstrated against those methods and simpler baselines.

## Implemented in this milestone

- `orthography.py` segments Devanagari into orthographic units.
- Written conjuncts such as `प्र` and `क्या` remain intact as consonant clusters.
- Vowel signs and independent vowels are represented as structured values.
- Spaces and punctuation are retained for later prosody planning.
- Unit tests cover vowels, matras, conjuncts, spaces, and punctuation.

## Explicitly not implemented yet

- No articulatory gesture planner.
- No vocal-tract or airflow simulator.
- No audio rendering from Hindi text.
- No trained speaker identity, emotion, or natural prosody.
- No proof that the proposed architecture is novel or will sound human.

## Validation gates

1. Orthographic segmentation tests pass.
2. Gesture plans are context-sensitive and continuous across akshara boundaries.
3. Generated audio contains recognisable Hindi words for listeners who did not
   design the system.
4. Complete sentences remain intelligible and sound natural.
5. Compare against established articulatory synthesis baselines; stop or revise
   if the new approach offers no measurable benefit.

No datasets are downloaded, no training is started, no workflow is dispatched,
and no branch is merged or published as a release by this milestone.
