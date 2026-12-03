# CurioMotion Meaning-Reaction Engine (MRE)
## Research model and prototype status

**Status:** an experimental reaction-medium signal generator has been implemented. It is not yet a speech generator, and no novelty or patentability claim is made.

## 1. Correct scope

The original concept described a path from communicative intention to audible behaviour. The current prototype implements only a small part of that path: abstract timing controls drive a coupled nonlinear reaction medium, whose evolving state is projected into an audio signal.

Important distinction: **“मा” is a syllable target, not a meaning.** The current controls do not understand Hindi, semantics, or the identity of /maː/. A later linguistic-intention layer would be a separate research problem.

## 2. Current mathematical model

Let the medium contain N cells. Each cell has an activation state u_i and a recovery state v_i. The system evolves continuously in time:

```
du_i/dt = u_i - u_i^3/3 - v_i + k * Laplacian(u)_i + input_i(t)
dv_i/dt = epsilon * (u_i + a - b*v_i)
```

The first cell receives a bounded input controlled by three abstract timing values:
- activation: strength and duration of the initial stimulus;
- persistence: level of sustained drive;
- release: how the sustained drive fades.

The output is a fixed spatial projection:

```
audio(t) = sum_i weight_i * u_i(t)
```

The weights are fixed and contain no phoneme-specific or target-specific waveform. The implementation uses a midpoint integration step and deterministic initial conditions.

These equations describe an experimental dynamical system. They are not claimed to be new mathematics, and related nonlinear and excitable-media systems are established research areas.

## 3. What is implemented

- Independent package: `engine/voice/mre/`
- Coupled reaction-medium dynamics in `dynamics.py`
- Mono 16-bit PCM WAV writer in `renderer.py`
- Public package exports in `__init__.py`
- Unit tests in `tests/test_mre_reaction_engine.py`

The MRE path does not call the existing phoneme frontend, source-filter vowel synthesizer, or connected-phoneme renderer.

## 4. What is not implemented

- Hindi understanding or meaning-to-speech conversion.
- A verified /m/ onset or /aː/ vowel.
- A recognisable or natural Hindi voice.
- Speaker identity, accent, prosody, coarticulation, or sentence-level narration.
- Listener-feedback learning or autonomous rule discovery.
- Evidence that this architecture is original or patentable.

A non-silent WAV is only an audio signal. It is not evidence of speech intelligibility.

## 5. Required validation

The software checks should cover determinism, numerical stability, bounded output, parameter sensitivity, and valid WAV encoding.

A separate blinded human study is required for linguistic identity. It must test /maː/ against /aː/, /paː/, and /naː/, with listeners who did not tune the system. Naturalness must be measured separately from identity. Do not claim success unless these tests are actually run and pass.

## 6. Novelty and stop conditions

The reaction-medium approach may overlap with known nonlinear dynamical systems, excitable media, cellular/reaction-diffusion models, direct signal synthesis, and human-in-the-loop optimisation. The use of these equations, a reaction state, or the MRE name is not a novelty claim.

Stop or redesign if:
1. the output is not distinguishable from generic non-speech sound;
2. speech recognition requires a hidden phoneme sequence or target-specific audio template;
3. the sound output becomes an ordinary formant/vocoder/phoneme renderer under another name;
4. it fails against a simpler baseline under the same constraints.

## 7. Safety and scope boundary

No training, external dataset download, workflow dispatch, branch merge, public release, or YouTube upload is authorised by this research prototype. WAV rendering is available as a local function, but no audio file has been generated or published as part of this commit.
