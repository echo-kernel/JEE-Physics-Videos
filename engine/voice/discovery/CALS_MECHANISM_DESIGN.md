# CurioMotion Candidate Mechanism: Counterfactual Acoustic Law Search

**Status:** candidate algorithm for falsification; not a proven novel invention.
**Branch:** `speech-law-discovery-research`
**Purpose:** turn the vague "discover speech laws" idea into an executable research question and a falsifiable algorithm.

## 0. Critical boundary

No honest researcher can guarantee that a mechanism is "non-existing" from brainstorming. The search results already show extensive prior art in dynamic-constraint TTS, sample-level recurrent sound synthesis, data-driven synthesis, perceptual evaluation and speech generation from non-audible signals. Relevant examples:
- Dynamic-constraint TTS patent: https://patents.google.com/patent/EP2109096A1/en
- Sample-level recurrent sound synthesis: https://pmc.ncbi.nlm.nih.gov/articles/PMC7924416/
- Data-driven concatenative sound synthesis: https://dafx.de/paper-archive/2000/pdf/Diemo_Schwarz_cussdafx.pdf
- Speech synthesis from subvocal EMG: https://pmc.ncbi.nlm.nih.gov/articles/PMC8740708/

Therefore this document does not claim that program search, feedback, minimal pairs, causal graphs, or procedural audio are new. It proposes one precise combination to test and compare with the closest prior art.

## 1. Candidate mechanism

Working name: **Counterfactual Acoustic Law Search (CALS)**.

Central hypothesis:
> Instead of learning a direct text-to-waveform mapping or storing speech units, discover a compact executable set of causal transformations by repeatedly asking which smallest intervention makes a listener distinguish one linguistic target from a contrastive target.

The candidate's potential distinction is not "using feedback" or "generating sound mathematically". It is the proposed *counterfactual intervention loop*: each search step must identify a minimal causal edit to a generative program that changes the intended listener category while preserving already-satisfied contrasts and temporal continuity.

This is only a hypothesis. Minimal intervention, program synthesis, active learning and contrastive testing are established ideas separately. The combination may also have prior art.

## 2. Formal representation

A candidate generator is a typed directed acyclic program:

`P = (V, E, \theta, T)`

- `V`: typed operations (time base, bounded integrator, nonlinear map, delay, event gate, envelope, mixer, output).
- `E`: causal data-flow edges.
- `theta`: numerical constants and discrete operator settings.
- `T`: duration and sampling schedule.

The program receives a linguistic constraint object `L`, not a phoneme recording:
- target label and contrast set;
- required order of distinctive features;
- permitted duration interval;
- continuity and amplitude bounds;
- language-specific target metadata.

The output is a newly computed waveform `x_P(t; L)`. No audio units are retrieved or concatenated.

**Important:** this grammar is a search space, not a claim of a new physical theory. If the winning program is merely an ordinary oscillator/filter/formant synthesizer, the novelty hypothesis fails.

## 3. Counterfactual search loop

For target `a` and contrastive target `b`:

1. Generate a candidate program `P` for `a`.
2. Collect blinded listener labels for the candidate and contrast trials.
3. Find the smallest edit `delta P` predicted to change the listener's classification from `b` to `a`.
4. Apply only that edit, preserving constraints already passed.
5. Test both `a` and `b` again in randomized order.
6. Retain the edit only if held-out listeners show a reliable improvement without breaking earlier contrasts.
7. Repeat until the candidate passes pre-registered criteria or the search budget is exhausted.

The "smallest edit" is defined lexicographically:
- fewest graph edits;
- then fewest changed parameters;
- then lowest waveform discontinuity;
- then lowest computational cost.

This ordering is explicit so the algorithm is reproducible.

## 4. First Hindi experiment

Use `/maː/` ("मा") as the first target and a carefully selected contrast set, e.g.:
- `/aː/` (vowel without nasal onset);
- `/paː/` (oral stop onset);
- `/naː/` (different nasal place);
- a duration control.

The target labels and contrast set must be checked by a Hindi phonetics specialist before listener testing. Do not assume orthographic labels alone define the correct pronunciation.

No recordings are used to construct the signal. Listener responses are labels only; do not record listeners' voices. If human testing is unavailable, automated proxy metrics may debug code but cannot prove intelligibility.

## 5. Objective and acceptance criteria

A candidate is evaluated on:
- blinded identification accuracy on held-out listeners;
- confusion matrix for the contrast set;
- temporal continuity and clipping;
- repeatability under fixed seed and parameters;
- generalization to a new duration and a new contrast;
- program size, runtime and memory;
- whether its final mechanism collapses to a known synthesis family.

Pre-register the listener protocol and use confidence intervals. Do not tune against the held-out set.

No claim of "natural", "male", "professional", or "original voice" follows from identifying one syllable. Those are later and separate experiments.

## 6. Mandatory novelty falsification

Before coding a full generator, compare the exact claims and algorithm steps against:
- inverse sound synthesis and synthesizer parameter search;
- program synthesis for audio;
- active learning and human-in-the-loop optimization;
- minimal-pair / contrastive phonetic learning;
- perceptual loss and perceptual audio coding;
- dynamic-constraint TTS and articulatory/source-filter synthesis;
- speech synthesis without parallel audio/text corpora.

Reject or redesign CALS if the closest prior art already discloses the same minimal-causal-intervention search for linguistic sound generation, or if the implementation reduces to tuning a known synthesizer.

A patentability opinion requires a professional search of full claims, families, priority dates and prosecution histories. This document is not legal advice.

## 7. Implementation gates

- **Gate 1 — Prior-art distinction:** write a claim chart against the closest five documents. If no defensible technical difference remains, stop.
- **Gate 2 — Search-grammar proof:** implement the typed program representation and deterministic candidate enumeration only; no audio engine yet.
- **Gate 3 — Synthetic-signal proof:** demonstrate deterministic output from the program grammar and automated constraint checks. This proves only code execution, not speech.
- **Gate 4 — Listener test:** only after ethical protocol and expert-checked contrasts, run blinded recognition.
- **Gate 5 — Generalization:** add a second Hindi syllable without storing a sound unit or adding a special-case waveform.

## 8. Immediate next engineering task

Implement only a **program-grammar and counterfactual-edit simulator** with unit tests. It should:
- represent typed operators and graph edges;
- enumerate legal single-edge/operator/parameter edits deterministically;
- score structural constraints (not human intelligibility);
- log every edit and reason;
- never generate or upload audio by default.

This isolates the proposed search mechanism from conventional synthesis. It also lets us test whether the counterfactual edit process is genuinely useful before we build a sound generator.

## 9. Decision

CALS is the most precise candidate currently on the table, but it is not established as new. The first implementation should be a falsification tool, not a voice engine. If prior art defeats the mechanism, discard it rather than rename it.


## 10. Prior-art review update — 2026-12-03

A targeted search found prior work that is substantially closer to the current CALS implementation than the initial comparison list:

- **AGeSS / Automatic Generation of Sound Synthesis Techniques (MIT thesis, 2001):** formulates sound-synthesis technique design as a search over valid functional forms and parameters; represents synthesizer topologies as graphs/expression trees; uses genetic programming and analytical/perceptual distance measures. https://dspace.mit.edu/entities/publication/cf010a96-1e5d-48d7-9a43-4f0f6079de97
- **Automatic Design of Sound Synthesis Techniques by means of Genetic Programming (AES, 2002):** searches functional forms, fits parameters and evaluates target-vs-generated sound with a psychoacoustic model. https://aes.org/publications/elibrary/elibrary-page/?id=11250
- **White Box Search over Audio Synthesizer Parameters (2023):** searches synthesizer patch connections and parameters to match a target sound. https://gfx.cs.princeton.edu/gfx/pubs/Yang_2023_WBS/yang-white-box-2023.pdf
- **AudioGenX (AAAI 2025):** applies factual/counterfactual perturbation objectives to explain text-to-audio generation at the audio-token level. This is not the same task as CALS, but it shows counterfactual audio reasoning is not itself a novelty claim. https://ojs.aaai.org/index.php/AAAI/article/view/33950

### Updated assessment

The present typed graph, operator substitution, parameter stepping, connection rewiring and candidate scoring are **not a defensible novelty claim**. They sit directly inside the established family of graph-based sound-synthesis search and synthesizer-parameter optimization. The current simulator's structural score is also only a software placeholder: it does not model listener judgments, acoustic outcomes, phonetic distinctions or preservation of previously passed contrasts.

The narrower counterfactual listener-guided loop remains an unproven research question, not an established invention. The sources above do not by themselves prove that exact loop was previously disclosed, but they make any broad claim of a new sound-synthesizer search method untenable. A proper claim chart and full patent-family search would still be required before any novelty or patentability conclusion.

### Decision gate

Do not expand the current graph search into a voice engine or describe it as original technology. First compare the exact proposed listener-guided minimal-intervention protocol against AGeSS, later synthesizer-search systems, active-learning/psychophysics methods and speech-specific contrastive learning. If the only remaining difference is applying known search and listener feedback to Hindi phonetic targets, treat that as an application/integration rather than a new synthesis principle and pivot to a genuinely different mechanism.
