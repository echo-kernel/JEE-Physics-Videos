# CurioMotion Hindi Voice Research — MRE v0.3

This branch contains a Hindi orthographic frontend, coarse gesture planner,
and first dependency-free acoustic experiment. **It is not yet a working
Hindi speech engine and must not be presented as human-like narration.**

## Pipeline
1. `orthography.py`: segments Devanagari into written aksharas.
2. `gestures.py`: maps units to seven coarse articulatory control trajectories.
3. `acoustics.py`: renders pulse-like excitation, deterministic aspiration
   noise, and three time-varying parallel resonators.
4. `dynamics.py` / `renderer.py`: separate non-speech reaction-medium experiment.

## Try the acoustic experiment
```python
from engine.voice.mre import plan_hindi_gestures, sample_gesture_plan, render_gesture_audio
plan = plan_hindi_gestures("नमस्ते भारत")
frames = sample_gesture_plan(plan, sample_rate=200)
audio = render_gesture_audio(frames, sample_rate=16000, f0_hz=120)
print("samples:", len(audio), "seconds:", len(audio)/16000)
```
The function returns floating-point samples; it does not write a file.

## Tests
```bash
python -m unittest tests.test_mre_hindi_orthography tests.test_mre_hindi_gestures tests.test_mre_hindi_acoustics -v
python -m unittest tests.test_mre_reaction_engine -v
```

## Limitations and scientific status
Resonances use coarse hand-authored mappings, not measured vocal-tract
geometry. The model omits validated articulatory geometry, glottal
aerodynamics, consonant-specific releases, calibrated nasal coupling, speaker
identity, Hindi prosody, phoneme alignment, and perceptual training. It may
sound buzzy, vowel-like, or electronic; intelligibility and naturalness are
unproven.

Source-filter and articulatory speech synthesis are established research
directions. This is a transparent baseline, not a claim of a new principle,
novelty, or patentability. A new contribution requires a precise distinction
from prior art and controlled comparisons.

**Success criterion:** blinded Hindi listeners must correctly identify words
and complete sentences, with naturalness scored separately. Until then this
is a research prototype, not a working Hindi voice.
