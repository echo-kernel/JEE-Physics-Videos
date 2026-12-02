# CurioMotion Explains — Illustrated Science Shorts Standard

## Visual direction
Science Shorts must use an illustrated classroom-story language rather than a sequence of isolated geometric slides:
- Warm paper / ink palette with layered environments and props.
- Recurring teacher and student characters with readable faces, gestures and purposeful movement.
- A story-led hook, then a visual transition into the science.
- Scientific cutaways must be accurate, labelled, uncluttered and animated to show cause and effect.
- Show scale changes (real-world object → component → mechanism → useful outcome).
- Use motion to explain: moving particles, current paths, arrows, callouts, camera-like zooms and scene transitions.
- End with a compact visual recap.

## Free toolchain
- Manim Community Edition for authored vector scenes, diagram animation and compositing.
- Piper TTS Ryan voice for offline narration.
- FFmpeg for validation and final encoding.
- Blender and/or Krita/OpenToonz may be introduced for more complex 3D models and hand-drawn frame animation, without making paid services a requirement.

## Quality gates
- Shorts: 1080 × 1920, 30 fps.
- Narration timing must remain aligned with each scene.
- Verify output dimensions and frame rate with ffprobe.
- Check that every narration section has a corresponding visual section.
- Keep rendering manual-only. YouTube upload remains a separate explicit opt-in and defaults to OFF.
- Never render or upload as a side effect of editing this standard.
- A source-code change is not proof of visual quality; inspect a rendered preview before calling the standard achieved.
