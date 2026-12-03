# CurioMotion Engine — Architecture and Quality Roadmap

This folder is the foundation for a repository-native educational animation engine. The goal is professional, polished science and JEE explainer videos without depending on Blender or Manim as the scene/animation authoring system.

**Status:** architecture and initial deterministic timeline/scene core. No render, upload, or scheduled production is enabled by this work.

## Product target

- Full lessons: 1920×1080, 30 FPS, H.264/AAC.
- Shorts: 1080×1920, 30 FPS.
- Script-driven scenes with deterministic timelines and reusable components.
- Teacher-led explanation: progressive drawing, cursor/stylus, labels, equations, diagrams and concept-specific animation.
- High-end visual direction: deliberate composition, smooth motion, depth, lighting, shadows, material response, camera movement, transitions and sound design.
- Physics accuracy and legibility take priority over decorative effects.

## Important quality commitment

The target is professional visual quality comparable to polished paid-software productions. This is a target, not a claim that the engine already achieves it. Quality must be demonstrated by rendered evidence and a review gate. If the prototype looks like slides, static vector art, has weak motion, or contains clipped text, it fails and must be improved before migration.

## Architecture

1. **Scene/timeline:** deterministic declarative scenes, objects, tracks, easing, audio cues and safe-area constraints.
2. **2D teaching renderer:** typography, equations, diagrams, graphs, vector arrows, annotations, handwriting reveals and cursor motion.
3. **2.5D/3D renderer:** geometry, meshes, camera, materials, textures, lighting, shadows, ambient occlusion, particles and instancing.
4. **Audio:** offline TTS, phoneme timing, pauses, pronunciation dictionaries, ducking and loudness checks.
5. **Output:** FFmpeg encoding/muxing backend; verify dimensions, FPS, duration, audio stream and decode integrity.
6. **QA:** deterministic tests, frame checks, overflow/overlap checks, audio synchronization, contact sheets and human review.

“Our own engine” means our own scene model, timeline, composition, animation logic and educational tooling—not rewriting video codecs, font rasterizers or every graphics primitive from scratch. Foundational libraries may be used behind our interfaces.

## Initial implementation

- `engine/core/timeline.py`: frame-accurate timeline and easing tracks.
- `engine/core/scene.py`: validated scene and object model.
- Next: renderer interface, Pillow-based 2D reference backend, then GPU-accelerated 2.5D/3D backend.

## Voice system: frequency and speech

A voice is not just one frequency. Natural speech changes fundamental frequency (pitch), harmonics, vocal-tract formants, consonant noise, timing, stress and intonation continuously. A single oscillator controlled by frequency can make tones or robotic speech, but cannot independently produce natural words.

Build a CurioMotion Voice Lab in stages:
- **DSP foundation:** waveform generation, pitch/F0 tracking, harmonic analysis, filters, envelopes, formant resonators and spectrograms.
- **Pronunciation/prosody layer:** phonemes, durations, pauses, stress, pitch contours and language-specific phonology.
- **Speech synthesis:** connect the phoneme/prosody representation to a trainable neural acoustic model and vocoder, or start with a small formant synthesizer as a transparent research baseline.
- **Voice training:** use recordings the user owns or has permission to use, with a documented dataset and consent. Do not claim that a frequency measurement alone can recreate a person's voice.
- **Integration:** export timed WAV segments and align phoneme/word timing to scene events.

Frequency controls can shape pitch and timbre, but high-quality Hindi/English speech requires a speech model and suitable voice data. Keep the current offline Piper voice available as a fallback until our own system passes listening tests.

## Phased build plan

1. **Foundation:** scene schema, timeline, coordinate system and deterministic tests.
2. **2D teaching renderer:** typography, equations, shapes, diagrams, graphs, progressive writing and cursor.
3. **Motion system:** keyframes, easing, object paths, camera moves, transitions and particles.
4. **3D core:** meshes, perspective camera, materials, lighting and shadows; add physics-oriented assets.
5. **Voice Lab:** frequency analysis, formant synthesis experiments, phoneme/prosody representation and neural TTS research.
6. **Audio/video pipeline:** voice timing, FFmpeg export and technical validation.
7. **Solar-panel quality prototype:** one 30–60 second story with a detailed photovoltaic cutaway, animated photons/electrons, energy flow, inverter explanation, camera movement and narration.
8. **Quality review:** inspect the actual 1080p render. Iterate until it meets the agreed visual standard.
9. **Migration:** only after acceptance, port Shorts and JEE lesson production away from Manim/Blender dependencies.
10. **Daily automation:** only after stable rendering, retry/resume, idempotency, quality gates and explicit upload controls are implemented.

## Workflow safety

- Engine development must not trigger video rendering or YouTube upload.
- Keep engine work on an isolated branch until reviewed.
- Never auto-publish a failed or unreviewed render.
- Daily publishing is a later production capability, not part of the foundation phase.
- Do not change existing workflows or secrets as part of the engine foundation without a separate review.

## Prototype acceptance checklist

- [ ] 1080p landscape export, 30 FPS, valid audio/video streams.
- [ ] Coherent visual story, not a slideshow.
- [ ] Detailed, layered scientific cutaway.
- [ ] Animated photons/electrons and energy transfer.
- [ ] Smooth camera movement and transitions.
- [ ] Readable labels and no clipping at phone size.
- [ ] Narration synchronized to visual events.
- [ ] No rendering/decode/audio errors.
- [ ] Human reviewer approves the complete video.

Only mark the prototype accepted after the actual output has been inspected.
