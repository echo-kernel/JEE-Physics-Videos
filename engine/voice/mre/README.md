# CurioMotion Hindi Voice Research — MRE v0.2

This repository branch contains an experimental Hindi text frontend and
articulatory gesture planner. **It does not yet generate speech audio.**

## Current pipeline

1. `orthography.py`: segments Devanagari into written aksharas and preserves
   conjuncts, vowel signs, modifiers, spaces, and punctuation.
2. `gestures.py`: creates coarse articulatory control targets for consonants
   and vowels and samples smooth time trajectories.
3. `dynamics.py` and `renderer.py`: a separate reaction-medium sound experiment.
   Its output is not speech and is not used as if it were Hindi narration.

## Try the gesture planner

```python
from engine.voice.mre import plan_hindi_gestures, sample_gesture_plan

plan = plan_hindi_gestures("नमस्ते भारत")
frames = sample_gesture_plan(plan, sample_rate=200)
print("duration:", plan.duration)
print("frames:", len(frames))
print("first control state:", frames[0].state)
```

Each frame contains seven abstract controls: jaw opening, tongue height,
tongue frontness, lip rounding, lip aperture, velum opening, and glottal
voicing. Values are normalised from 0 to 1.

## Tests

```bash
python -m unittest tests.test_mre_hindi_orthography tests.test_mre_hindi_gestures -v
python -m unittest tests.test_mre_reaction_engine -v
```

## Limitations

The mappings are coarse assumptions, not measured human anatomy. There is no
validated airflow solver, vocal-fold source, acoustic radiation model, speaker
identity, prosody model, or text-to-audio renderer yet. Gesture-based and
articulatory synthesis have prior art; no novelty or patentability claim is made.

**Success criterion:** blinded Hindi listeners must correctly identify generated
words and complete sentences, and judge naturalness separately. Until then,
this is a research prototype, not a working Hindi voice.
