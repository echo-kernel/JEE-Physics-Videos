# CurioMotion Meaning-Reaction Engine (MRE)
## Mathematical model v0.1 — research proposal, not a validated invention

**Status:** conceptual design only. No audio generation, training, workflow, or deployment is performed by this document.

## 1. Design objective

Test whether a speech-like utterance can be generated from a communicative intention through a continuously evolving reaction system, without beginning from stored recordings, phoneme waveforms, a phoneme-to-waveform table, a pretrained TTS model, or an explicit human vocal-tract simulation.

The first target is the Hindi syllable **मा** (/maː/). This is deliberately a narrow feasibility test, not a claim that the system can already speak Hindi.

## 2. Core proposal

MRE treats an utterance as a trajectory through a learned *reaction space*. A target meaning and communicative context create a pressure on the internal state. The state evolves; its trajectory drives a separate continuous sound-producing medium. The system receives a listener's judgment and modifies the reaction law.

The proposed chain is:

`communicative intention → reaction dynamics → medium excitation → audible signal → listener judgment`

The engine must not store a hidden pronunciation template for the target. If the implementation needs a phoneme label or a stored acoustic exemplar to produce /maː/, this version fails its own design constraint.

## 3. State definition

At discrete time step t, define:

[
X_t=(m,c,r_t,q_t,y_t)
]

- (m): target communicative intention, represented as task-level features (for the first experiment: request the listener to recognise the utterance as “मा”).
- (c): context, such as speaking style and intended duration.
- (r_t): internal reaction state.
- (q_t): state of the sound-producing medium.
- (y_t): emitted audio sample or short audio frame.

The reaction state is not a phoneme sequence. It is a continuous vector:

[
r_t in mathbb{R}^k
]

The medium state is also continuous:

[
q_t in mathbb{R}^n
]

The dimensions k and n are implementation choices to be experimentally justified, not assumed to correspond to vocal organs or phonemes.

## 4. Dynamics

The reaction state evolves under an intention-dependent field:

[
r_{t+1}=r_t+Delta t,F_	heta(r_t,m,c,q_t)
]

The medium evolves in response to the reaction state:

[
q_{t+1}=q_t+Delta t,G_phi(q_t,r_{t+1})
]

The audible output is:

[
y_t=H_psi(q_t,r_t)
]

Here, (F_	heta), (G_phi), and (H_psi) are unknown mechanisms to be designed and tested. These equations are a formal scaffold; they do not themselves solve speech generation and are not claimed as novel mathematics.

## 5. Learning rule: reaction correction, not pronunciation lookup

After a listener hears an output, collect a judgment:

[
J=(	ext{identity},	ext{confidence},	ext{naturalness})
]

For the first experiment, identity is the primary measure. Naturalness is recorded separately so a recognisable but robotic sound is not mistaken for a professional voice.

The system proposes a small intervention (delta) to its reaction dynamics and compares the result:

[
delta^*=argmin_{deltainmathcal{D}}
left[
L_{	ext{listener}}(m,y_{	heta+delta})
+lambda C(delta)
+mu P(delta)
ight]
]

- (L_{	ext{listener}}): measured failure to recognise the target.
- (C(delta)): complexity or size of the intervention.
- (P(delta)): penalty for damaging already-passed contrast tests.
- (lambda,mu): weights selected before the experiment.

This is a proposed experimental rule, not evidence of a new learning algorithm. It may overlap with existing black-box optimisation and human-in-the-loop learning.

## 6. First experiment: “मा”

### Required contrast set

The listener must distinguish:

- /maː/ — target
- /aː/ — vowel-only contrast
- /paː/ — different initial consonant
- /naː/ — different nasal consonant

These contrasts are diagnostic. A system that produces a generic humming vowel for every target has not passed.

### Experimental procedure

1. Initialise the reaction state and medium without loading any speech recording or target-specific waveform.
2. Provide the target intention for /maː/.
3. Run the coupled reaction and medium dynamics to emit a candidate sound.
4. Present the sound in a blinded listening test.
5. Record identity judgments and confidence.
6. Apply one bounded intervention to the reaction law.
7. Repeat with the same target and the contrast set.
8. Freeze the model and test on listeners who did not guide its development.

### Pass conditions

- At least 80% correct identification of /maː/ in a blinded test with at least 20 listeners.
- At least 75% correct discrimination across the four-item contrast set.
- No target-specific prerecorded audio, phoneme waveform, pretrained TTS, or explicit vocal-tract simulator.
- Reproducible output from a fixed model state and random seed.
- A full audit of every component used by the output function (H_psi).

These are proposed engineering gates, not achieved results. A larger and properly powered study would be needed for strong evidence.

## 7. Novelty and failure checks

MRE must be compared against prior work in:
- dynamical systems and recurrent signal generation;
- black-box and human-in-the-loop optimisation;
- direct audio generation and neural vocoders;
- articulatory and physical sound synthesis;
- perceptual and contrastive sound design.

The equations above are generic. The name MRE, the use of a reaction state, or the listener-feedback loop alone cannot establish novelty.

**Immediate falsification conditions:**
1. The output module is effectively a conventional vocoder or phoneme-conditioned synthesizer.
2. The reaction state merely hides a phoneme sequence.
3. Listener feedback only tunes ordinary synthesizer parameters.
4. The system cannot produce a distinguishable /m/ onset and sustained /aː/ vowel without target-specific templates.
5. The method performs no better than a simpler baseline under the same constraints.

If any condition holds, do not market this as a new speech-generation principle. Redesign or abandon the hypothesis.

## 8. Current unresolved engineering question

The central unsolved component is (H_psi): a concrete sound-producing mechanism that converts a reaction trajectory into intelligible audio without importing a conventional speech generator under another name.

Until that component is specified and tested, MRE is an architecture hypothesis, not a functioning voice engine.

## 9. Scope boundary

This document authorises no training, dataset download, audio rendering, video rendering, workflow execution, branch merge, or public release. All future work remains isolated to the research branch unless separately approved.
