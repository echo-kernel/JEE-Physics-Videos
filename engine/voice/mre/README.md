# MRE experimental prototype

MRE v0.1 is a separate experimental audio generator based on a coupled
reaction-medium simulation. It is deliberately isolated from the existing
phoneme-based voice renderer.

## What it currently does

- Evolves a one-dimensional array of coupled nonlinear reaction cells.
- Drives the first cell using three abstract timing controls: activation,
  persistence, and release.
- Reads the evolving medium through one fixed spatial projection.
- Produces a deterministic mono signal and can write it as a WAV file.
- Uses no recordings, phoneme waveforms, pretrained TTS, formant tables, or
  explicit vocal-tract simulation in this experimental path.

## What it does not do

- It does not understand Hindi or convert meaning into speech.
- It does not currently produce a verified /maː/ syllable.
- It does not have a Hindi grammar, prosody model, speaker identity, or
  intelligibility guarantee.
- It is not a professional voice engine.
- Its use of coupled nonlinear dynamics is not itself a novelty claim; related
  dynamical and reaction-diffusion systems are established research areas.

## Run locally

From the repository root:

```python
from engine.voice.mre import write_reaction_wav

write_reaction_wav("mre_experiment.wav")
```

The generated WAV is a research signal. Do not use it as narration or claim it
is Hindi speech.

## Validation

Run:

```bash
python -m unittest tests.test_mre_reaction_engine -v
```

The tests check determinism, finite bounded output, parameter sensitivity,
input validation, and WAV formatting. They do not test speech recognition,
naturalness, novelty, or patentability.

## Next complete research gate

A blinded listening experiment must establish whether any output carries
repeatable linguistic identity. If it does not, this mechanism is a sound
experiment, not a speech-generation breakthrough, and must not be promoted as
one.
