# Experimental dual 3D production system

This repository now tracks two independent upstream production engines. They are **not one merged renderer**: they use different scene models and visual styles, so forcing their Python APIs together would create a fragile system.

## Pinned upstream sources

| Engine | Pinned revision | Intended role |
|---|---|---|
| [Cinematic Pipeline](https://github.com/Kitolochi/cinematic-pipeline) | `47c60def0f01baab87f110b503ecb9678f0133ee` | Cinematic shots: camera movement, lighting rigs, materials and VFX |
| [Stopmo Studio](https://github.com/bkrabach/stopmo-studio) | `4813bfd72a7cd543ce1dc5e381a8a1e0d86b7185` | Character-led miniature/puppet scenes, stepped animation and editable film assembly |

Both upstream projects are MIT-licensed at the pinned revisions. Their third-party assets, fonts, voice models and optional tools keep their own licenses. Do not assume those assets are included or cleared for commercial use.

## Intended production flow

1. Write a shot plan and define the intended visual style.
2. Use Stopmo Studio for scenes where handcrafted miniature sets, toy/puppet characters and stepped motion are appropriate.
3. Use Cinematic Pipeline for separate cinematic inserts, establishing shots, product-style reveals or effects-heavy shots.
4. Export shots as image sequences or video, then assemble and mix with FFmpeg.
5. Review representative frames and a short rough cut before scaling to a full lesson.

The two engines are alternatives per shot, not automatic converters. A Stopmo character/scene cannot simply be imported into Cinematic Pipeline with its animation intact without a separately engineered interchange step.

## Compatibility and known limits

- Stopmo Studio v0.1 is documented as a source-only research prototype. Its documented development baseline is macOS/Blender 5.3; Linux needs a smoke test, and Windows end-to-end support is not promised.
- Cinematic Pipeline's README documents Blender 5.0+ and an NVIDIA GPU as preferred for Cycles; CPU rendering is possible but may be much slower. Some VFX/assets/templates are described as roadmap or phase work.
- The cinematic sample fighter-jet template itself uses a cone placeholder until a real model is supplied. Camera/light/material code does not create production-quality character assets by itself.
- GitHub-hosted runners are not guaranteed to provide a GPU. Higher resolution or more samples cannot fix weak models, poor animation, staging or art direction.
- The CI workflow added here runs source/unit checks for both pinned projects. It does **not** prove Blender rendering, visual quality, audio quality, or end-to-end Linux compatibility.

## Quality gate before a full video

Do not start a 10-minute render until all of these are true:

- Both pinned source test suites pass.
- A real Blender render completes on the intended runner.
- At least one representative frame from each engine is visually inspected.
- A short assembled MP4 is checked for framing, motion, continuity, audio and measured dimensions/duration.
- Actual render time and storage use are measured.

Until those gates pass, this is an experimental integration—not a verified professional-grade video generator.
