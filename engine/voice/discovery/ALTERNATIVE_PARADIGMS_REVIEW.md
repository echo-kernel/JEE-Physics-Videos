# CurioMotion Voice Engine — Alternative Paradigms Review

**Date:** 2026-12-03  
**Status:** exploratory map; no novelty claim  
**Branch:** `speech-law-discovery-research`

## Why this review exists

The current CALS simulator searches typed signal graphs and parameters. That is too close to established automatic sound-synthesis design, especially AGeSS (2001/2002). The project must not treat a renamed version of a known synthesis family as an invention.

## Established families that must not be relabelled as new

1. **Mechanical / electromechanical speech machines:** physical devices with air pressure, vibrating reeds or membranes, and shaped resonant passages. Historical review: https://experts.arizona.edu/en/publications/history-of-speech-synthesis/
2. **Articulatory / biomechanical synthesis:** computational or mechanical models of speech organs and their movements. Review: https://pmc.ncbi.nlm.nih.gov/articles/PMC9040071/
3. **Source-filter / formant / resonator synthesis:** excitation shaped by acoustic filters or resonances. Review: https://doi.org/10.3389/frsip.2023.1284100
4. **Concatenative / unit-selection synthesis:** selecting and joining recorded speech units. Review: https://pubmed.ncbi.nlm.nih.gov/2958525/
5. **Statistical and neural synthesis:** predicting acoustic or waveform representations from linguistic inputs. Review: https://pmc.ncbi.nlm.nih.gov/articles/PMC6614991/
6. **Automatic sound-synthesis design/search:** searching functional forms, topology graphs and parameters with evolutionary methods and perceptual objectives. AGeSS thesis: https://dspace.mit.edu/entities/publication/cf010a96-1e5d-48d7-9a43-4f0f6079de97 ; AES paper: https://aes.org/publications/elibrary/elibrary-page/?id=11250

These families cover much of the obvious space. Mechanical speech machines are not a shortcut to novelty: they have existed for centuries, and modern talking robots have continued that line of work.

## What this means for CurioMotion

- Do not expand CALS into a full voice generator yet.
- Do not describe the current DSP prototype as a new voice principle.
- Do not use a new name as evidence of novelty.
- Do not claim professional or natural Hindi speech from a single syllable experiment.
- Do not start training, rendering, or uploading as part of this research stage.

## Search question for the next stage

Find whether there is a defensible generation principle outside the following already crowded approaches:

- replaying, selecting, or concatenating stored speech;
- predicting speech from text with statistical or neural models;
- simulating vocal organs or their acoustic source-filter equivalent;
- searching ordinary sound-synthesizer graphs and parameters;
- using human listener feedback merely as an optimization score.

A candidate must specify a distinct physical or computational mechanism, explain how it converts linguistic intent into a continuous acoustic signal, and identify the nearest prior art. It must also be feasible to prototype without a voice donor, prerecorded phoneme library, pretrained TTS model, or paid external voice API.

## Stop condition

At this stage, the literature reviewed does **not** establish a genuinely new principle. That is an honest research result, not a failure to be hidden. Continue prior-art mapping before proposing implementation. If no defensible mechanism emerges, say so and recommend using a proven open system for practical narration rather than pretending an original engine exists.

## Sources consulted

- Story, *History of speech synthesis* (2019): https://experts.arizona.edu/en/publications/history-of-speech-synthesis/
- *Computer-Implemented Articulatory Models for Speech Production: A Review* (2022): https://pmc.ncbi.nlm.nih.gov/articles/PMC9040071/
- *A review of differentiable digital signal processing for music and speech synthesis* (2023): https://doi.org/10.3389/frsip.2023.1284100
- Klatt, *Review of text-to-speech conversion for English*: https://pubmed.ncbi.nlm.nih.gov/2958525/
- *Speech Technology Progress Based on New Machine Learning Paradigm* (2019): https://pmc.ncbi.nlm.nih.gov/articles/PMC6614991/
- García, *Automatic generation of sound synthesis techniques* (MIT thesis, 2001): https://dspace.mit.edu/entities/publication/cf010a96-1e5d-48d7-9a43-4f0f6079de97
- García, *Automatic Design of Sound Synthesis Techniques by means of Genetic Programming* (AES, 2002): https://aes.org/publications/elibrary/elibrary-page/?id=11250

This is a targeted literature map, not an exhaustive prior-art search or a patentability opinion.
