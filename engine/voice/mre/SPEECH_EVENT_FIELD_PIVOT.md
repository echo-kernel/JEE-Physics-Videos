# CurioMotion Speech Event Field (SEF) — architecture pivot

Status: design hypothesis only. This document does not claim a new scientific principle, a working voice, or patentable novelty.

## Why the current renderer is rejected as the voice path

The v0.3 renderer drives three generic resonators with a pulse/noise mixture. Its seven gesture controls do not determine realistic consonant acoustics. In particular, it has no explicit stop closure/release, aspiration timing, frication source, lateral/nasal anti-formants, place-specific burst spectrum, or measured coarticulation. A smooth vowel-like oscillator is therefore an expected failure, not a tuning problem.

Keep v0.3 as a reproducible failed baseline for comparison. Do not keep increasing its formant constants and call that progress.

## New working hypothesis: Speech Event Field (SEF)

Represent each spoken phone as a time-ordered set of *causal acoustic events*, not as one generic excitation signal. A phone is described by:
- a constriction/closure trajectory,
- a voicing state and onset/offset,
- one or more excitation events (periodic glottal flow, aspiration, turbulent frication, stop release burst),
- a time-varying resonant/cavity state,
- a transition constraint into the next phone.

The renderer must combine events according to their timing and physical interaction. It must not simply concatenate recorded syllables or blend existing voices.

This is a research architecture label, not a claim that event-based or articulatory synthesis is unprecedented. The individual ingredients have substantial prior art. Any novelty claim requires a prior-art review and a precisely stated differentiator.

## Pipeline (proposed)

1. **Hindi text normalization** — normalize Unicode, punctuation, numbers, abbreviations and spelling variants.
2. **Pronunciation layer** — produce an explicit phone sequence with stress/prosodic metadata. Preserve Hindi contrasts: dental/retroflex, aspirated/unaspirated, voiced/unvoiced, nasal, approximant, sibilant, and vowel length/quality. Handle inherent-schwa deletion with word-level rules and exceptions; never assume every written consonant has a pronounced schwa.
3. **Phone event compiler** — compile each phone into closure, constriction, voicing, aspiration, frication, burst and nasal-coupling events with durations and transition constraints.
4. **Coupled acoustic field** — solve event interactions through a tract/cavity representation. Separate voiced, turbulent and transient sources; use anti-resonances where required. The model must produce the acoustic differences between phones, not merely alter pitch or volume.
5. **Prosody controller** — generate phrase-level pitch, duration, energy, pauses and boundary tones. These controls must be independent from segment identity.
6. **Speaker consistency layer** — keep a stable male voice profile while allowing natural intonation and emphasis. A fixed F0 alone is not a speaker identity model.
7. **Evaluation harness** — compare with a conventional baseline and human Hindi recordings using blinded word recognition and naturalness ratings. The engine is not successful merely because the waveform is non-silent or deterministic.

## First implementation gate

Before writing another full renderer, build and test a Hindi phone representation for a small controlled set:
- अ, आ, इ, ई, उ, ऊ, ए, ऐ, ओ, औ
- क/ख, ग/घ, च/छ, ज/झ, ट/ठ, ड/ढ, त/थ, द/ध, प/फ, ब/भ
- म, न, ण, ङ, य, र, ल, व, स, श, ष, ह
- conjuncts and word-boundary contexts

For every test word, record the expected phone sequence and the specific contrast being tested. Include examples where schwa is retained and deleted. Do not claim broad Hindi coverage from this small test set.

## Acoustic acceptance gates

A candidate renderer must pass all of these in order:
1. **Contrast gate:** listeners can distinguish controlled minimal/near-minimal Hindi contrasts (for example dental vs retroflex and aspirated vs unaspirated) above chance.
2. **Word gate:** blinded Hindi listeners transcribe complete unseen words accurately.
3. **Sentence gate:** listeners correctly transcribe unseen connected Hindi sentences.
4. **Naturalness gate:** listeners rate it separately from intelligibility; no claim of human-like quality before this.
5. **Speaker gate:** voice remains recognizably consistent across sentences without robotic timing or fixed-pitch monotony.

Every gate needs a documented test set, sample count, scoring method and results. Unit tests alone cannot pass listening gates.

## Non-goals and guardrails

- No voice cloning or mixing existing voices as a substitute for an original generator.
- No prerecorded syllable concatenation presented as unlimited speech.
- No claims of "100% original", "first in the world", human-level quality, or patentability without evidence.
- No dataset download, model training, audio rendering, publishing, merge or workflow dispatch without explicit authorization.
- Keep the rejected v0.3 baseline intact so future comparisons remain honest.

## Immediate next task

Implement the Hindi phone inventory and a transparent text-to-phone prototype with explicit expected-output tests for a narrow set of words. This is a linguistic foundation only; it does not generate audio. Then design the event compiler against those phones.
