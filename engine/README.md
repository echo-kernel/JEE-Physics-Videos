# CurioMotion Engine — Architecture and Quality Roadmap

This folder is the foundation for a repository-native educational animation engine. The goal is professional, polished science and JEE explainer videos without depending on Blender or Manim as the scene/animation authoring system.

**Status:** architecture foundation only. No render, upload, or scheduled production is enabled by this document.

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

### 1. Scene and timeline layer
A declarative scene description with:
- scene duration and frame rate;
- objects, transforms, layers and depth;
- keyframes and easing curves;
- camera tracks;
- narration/audio cues;
- captions, equations and safe-area constraints;
- transitions and reusable scene templates.

The timeline must be deterministic: the same scene data and engine version produce the same frames.

### 2. 2D teaching renderer
A high-quality 2D layer for typography, equations, diagrams, graphs, vector arrows, annotations, handwriting reveals and cursor motion. It must support layout measurement and prevent clipping before rendering.

### 3. 2.5D/3D renderer
Build incrementally:
- geometry and meshes;
- camera and perspective projection;
- materials and texture mapping;
- lighting, shadows, ambient occlusion and reflections;
- particle systems and instancing;
- animation, rigging and camera paths.

Use foundational libraries where they materially reduce low-level work. “Our own engine” means our own scene model, timeline, composition, animation logic and educational tooling—not rewriting video codecs, font rasterizers or every graphics primitive from scratch.

### 4. Audio and narration
Support offline Piper voices, per-scene narration cues, timing alignment, pauses, pronunciation dictionaries, music/ambience ducking and final loudness checks. Keep language/voice configurable per series; do not silently change the established JEE lesson voice.

### 5. Video output
Use FFmpeg as the encoding/muxing backend. Render frames or scene segments, synchronize narration, then encode the final MP4. Verify dimensions, frame rate, duration, audio stream and decode integrity with ffprobe/ffmpeg.

### 6. Automated quality gates
A release candidate must pass:
- syntax/unit tests and deterministic scene tests;
- frame dimensions and frame-rate checks;
- no missing frames, black gaps, decode errors or audio gaps;
- safe-area, text-overflow and overlap checks;
- equation/diagram completeness checks where possible;
- narration duration and synchronization checks;
- contact-sheet inspection plus human review of the complete prototype.

A machine check cannot certify artistic quality alone. A human visual review is required before declaring the quality target achieved.

## Phased build plan

1. **Foundation:** define scene schema, timeline, coordinate system, renderer interfaces, deterministic test fixtures and documentation.
2. **2D teaching renderer:** typography, equations, shapes, paths, diagrams, graphs, progressive writing and cursor.
3. **Motion system:** keyframes, easing, object paths, camera moves, transitions, particles and timing.
4. **3D core:** meshes, perspective camera, materials, lighting and shadows; add physics-oriented reusable assets.
5. **Audio/video pipeline:** Piper integration, timeline synchronization, FFmpeg export and technical validation.
6. **Solar-panel quality prototype:** one 30–60 second story with a detailed photovoltaic cutaway, animated photons/electrons, energy flow, inverter explanation, camera movement and narration.
7. **Quality review:** inspect the actual 1080p render. Iterate until it meets the agreed visual standard.
8. **Migration:** only after acceptance, port Shorts and JEE lesson production away from Manim/Blender dependencies.
9. **Daily automation:** only after stable rendering, retry/resume, idempotency, quality gates and explicit upload controls are implemented.

## Workflow safety

- Engine development must not trigger video rendering or YouTube upload.
- Keep engine work on an isolated branch until reviewed.
- Never auto-publish a failed or unreviewed render.
- Daily publishing is a later opt-in production capability, not part of the foundation phase.
- Do not change existing workflows or secrets as part of the engine foundation without a separate review.

## Prototype acceptance checklist

- [ ] 1080p landscape export, 30 FPS, valid audio/video streams.
- [ ] A coherent visual story, not a slideshow.
- [ ] Detailed, layered scientific cutaway.
- [ ] Visible animated photons/electrons and energy transfer.
- [ ] Smooth camera movement and transitions.
- [ ] Readable labels and no clipping at phone size.
- [ ] Narration synchronized to the exact visual events.
- [ ] No rendering/decode/audio errors.
- [ ] Human reviewer approves the complete video.

Only mark the prototype accepted after the actual output has been inspected.
