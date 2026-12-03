# CurioMotion Voice Engine v0.2 — implementation status

## Goal

Develop a Hindi-first research engine that can eventually generate connected
sentences with a consistent original male voice. The existing MRE reaction
signal is not speech and is not treated as speech.

## Implemented

1. **Orthographic frontend:** `orthography.py` segments Devanagari into
   aksharas, preserves consonant clusters, matras, modifiers, spaces, and signs.
2. **Gesture planner:** `gestures.py` maps broad consonant place/manner and
   vowel categories to seven normalised control dimensions.
3. **Trajectory sampler:** produces smoothstep-interpolated time samples with
   small overlaps between adjacent gestures.
4. **Tests:** dedicated tests cover orthography and gesture-plan construction,
   conjunct handling, bounded samples, and invalid inputs.

## Control dimensions

- jaw opening
- tongue height
- tongue frontness
- lip rounding
- lip aperture
- velum opening
- glottal voicing

These are coarse abstract controls, not measured anatomical coordinates.

## Not implemented

- A validated articulatory or airflow physics solver.
- Vocal-fold excitation / voice source model.
- Acoustic radiation or a vocal-tract waveguide.
- Hindi stress, tone, sentence prosody, speaker identity, or emotion.
- Audio rendering from Hindi text.
- Human listening results or speech-recognition results.

## Scientific honesty

Gesture-based and articulatory speech synthesis have established prior art.
The current rule mappings are a prototype and are not claimed as novel,
physiologically accurate, or patentable. A useful new contribution would need
to outperform an established articulatory baseline under controlled tests.

## Next engineering gate

Validate gesture targets with Hindi phonetic references and native speakers.
Then implement and separately evaluate an acoustic model. Do not call the
system a voice engine capable of speech until blinded listeners reliably
identify intended Hindi words and sentences.
