# CurioMotion Hindi Voice Research

This isolated research branch contains several experiments. **It is not a
working Hindi speech engine and must not be presented as human-like narration.**

## Current architecture status

- `orthography.py`: segments Devanagari into written aksharas.
- `phones.py`: maps written units to explicit phone candidates and compiles
  those candidates into inspectable, coarse speech-event timelines.
- `gestures.py`: earlier coarse articulatory gesture planner.
- `acoustics.py`: earlier pulse/noise plus three-resonator renderer. This is a
  rejected audio baseline because its output was electronic/buzzy rather than
  intelligible human speech.
- `SPEECH_EVENT_FIELD_PIVOT.md`: documents the proposed Speech Event Field
  architecture and its acceptance gates.

## Inspect phone candidates and event timelines

```python
from engine.voice.mre import (
    compile_orthographic_phone_candidates,
    compile_speech_events,
)

phones = compile_orthographic_phone_candidates("खाना")
for phone in phones:
    print(phone)

events = compile_speech_events("खाना")
for event in events:
    print(event.start_s, event.end_s, event.phone, event.kind, event.place)
```

The event compiler distinguishes broad event classes such as oral closure,
release burst, aspiration, turbulent frication, nasal murmur and voiced vowel.
Its durations are engineering defaults, not measured Hindi timing. It currently
uses sequential events and does not model coarticulation, measured tract
geometry, airflow, or a calibrated glottis. It is not an audio renderer.

## Tests

```bash
python -m unittest \
  tests.test_mre_hindi_orthography \
  tests.test_mre_hindi_gestures \
  tests.test_mre_hindi_acoustics \
  tests.test_mre_hindi_phones -v
```

## Scientific and quality limits

The orthographic frontend does not resolve lexical schwa deletion, loanword
pronunciation, or all Hindi pronunciation variation. Phone labels and broad
place/manner groupings are a scaffold requiring review by Hindi phonetics
experts and comparison with measured speech.

Articulatory and event-based speech synthesis have established prior art.
"Speech Event Field" is a project architecture label, not a claim of a new
scientific principle, first-in-world invention, or patentability. Any novelty
claim requires a prior-art review and a clearly defined technical difference.

## Acceptance gates

1. Acoustic contrasts: blinded listeners distinguish controlled Hindi phone
   contrasts above chance.
2. Word recognition: listeners transcribe unseen generated Hindi words.
3. Sentence recognition: listeners transcribe unseen connected sentences.
4. Naturalness: rated separately from intelligibility.
5. Speaker consistency: stable voice identity with natural variation.

Unit tests only verify code behaviour. They do not establish intelligibility,
naturalness, human likeness, or a successful voice engine. No further audio
rendering, model training, dataset download, publishing, merge, or workflow
dispatch is performed by this code change.
