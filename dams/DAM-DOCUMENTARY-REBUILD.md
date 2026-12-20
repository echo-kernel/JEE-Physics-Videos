# Cinematic dam documentary rebuild

Entry point: `dams/how_a_dam_works.py`. This is a separate short-form Blender documentary, not a replacement for the 10–15 minute Manim JEE course.

- Blender 3.6+ engine selection; preview workflow offers EEVEE and a 16-sample denoised Cycles CPU benchmark.
- WAV duration detection plus ffprobe fallback for MP3/M4A/AAC/OGG when ffmpeg is installed.
- 30 fps; default 90 seconds. Set `DAM_NARRATION_AUDIO` to a WAV file, or to MP3/M4A/AAC/OGG when `ffprobe` is installed, to derive duration from the actual voiceover.
- Procedural terrain and roughness/bump materials; vegetation uses the same terrain height function; curved concrete dam; reservoir; intake and connected penstock; turbine-generator cutaway; separate spillway; transformer, pylons and connected conductors.
- Turbine and generator shafts rotate about their actual Y axes. Spillway ribbons use short staggered loops; grid pulses share one travel speed with phase offsets.
- Animated camera focus target, timed camera moves, non-overlapping HUD titles, AgX and compositor fog glow.

## Validation before production render
Run with `DAM_RENDER_MODE=preview` and a reduced `DAM_RESOLUTION_PERCENT` first. Inspect every preview image for geometry, framing, labels, flow continuity and material quality. A successful render is not proof of professional visual quality. Fix issues before using `DAM_RENDER_MODE=full`.

The Hindi narration text is the editorial script. This scene does not claim word-level audio alignment; its chapter windows are provisional until a final voiceover and timed shot sheet exist. YouTube upload remains a separate, explicitly approved step.
