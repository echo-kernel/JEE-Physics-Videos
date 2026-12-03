# CurioMotion Voice Engine v0.3 — implementation status

## Goal
Hindi-first research toward connected sentences and a consistent original
male voice. No claim of human-like quality until listening tests demonstrate it.

## Implemented
1. Devanagari akshara segmentation with conjunct and matra preservation.
2. Coarse seven-dimensional articulatory gesture planning and time sampling.
3. Experimental acoustic renderer: pulse-like excitation, deterministic
   aspiration noise, and three time-varying resonators.
4. Input validation and unit tests for numerical output and determinism.

## Not yet implemented
- Validated vocal-tract geometry, airflow, glottal aerodynamics, or radiation.
- Reliable consonant place/manner acoustics and calibrated nasal coupling.
- Hindi phoneme alignment, pronunciation exceptions, and sentence prosody.
- Speaker identity, naturalness controls, perceptual training, or intelligibility.
- A human listening evaluation. The current renderer may sound electronic.

## Scientific honesty
Source-filter and articulatory synthesis are established prior art. This
prototype is a baseline, not a claim of novelty or patentability. Any new
method must be distinguished from prior work and tested against baselines.

## Next gate
Run all unit tests, then obtain controlled listening and word-recognition
results from Hindi speakers before claiming speech generation.
