# Dam film — Popsci pilot brief

This is an isolated pilot workspace for adapting the pinned upstream Popsci engine to the existing Hindi dam explainer. It does not replace or edit the legacy renderer.

## Visual target

A cinematic, physically legible cutaway of a real hydroelectric dam in a mountain valley:
- Wide establishing shot: reservoir, steep valley, dam wall, downstream river, scale cues.
- Cross-section: intake tower, trash rack, intake gate, penstock, turbine hall, generator, transformer and transmission lines.
- Water path must be continuous and visually traceable from reservoir to outlet.
- Show spillway and gates as a separate flood-control path; do not imply all water passes through turbines.
- Turbine/generator sequence: moving runner, rotating shaft, generator rotor/stator, electrical output.
- Use believable concrete/rock/water materials, natural daylight, atmospheric depth, detailed terrain, physically plausible proportions.
- No floating props, blocky placeholder dam, unreadable labels, random glowing objects, or generic abstract cubes.

## First deliverable: 30-second opening sample

Do not render the whole film first. Produce only:
1. 5–8 seconds wide valley + reservoir + dam establishing shot.
2. 8–10 seconds slow camera move to the intake and dam cross-section.
3. 8–10 seconds reveal the penstock and turbine hall with visible water flow.
4. A short closing hold that clearly establishes the water-to-electricity route.

The sample must be rendered at final 1920×1080 composition. A lower-resolution lighting/material preview may be used during iteration, but final approval frames must be full-resolution.

## Human visual acceptance gate

Reject the sample if any of these fail:
- It reads unmistakably as a hydroelectric dam, not a rectangular building or abstract block.
- Reservoir, dam, spillway, intake, penstock, turbine hall and downstream channel are spatially coherent.
- Water flow is continuous and understandable.
- Terrain and dam have believable scale and integration.
- Camera movement is smooth; no clipping, floating geometry, broken shadows or sudden exposure shifts.
- Hindi narration and on-screen labels match the visible mechanism.
- Inspect the actual MP4 and selected full-resolution frames. Workflow success alone is not approval.

## Production constraints

- Narration is finalized before word-level alignment and shot timing.
- Keep this pilot isolated from the legacy 50-chunk workflow.
- Do not start full-film rendering until the opening sample passes human review.
- Never publish/upload to YouTube without explicit user approval.

## Current state

The upstream engine is pinned as a Git submodule at the commit recorded in `.gitmodules`. This brief is a production specification, not a claim that the dam scene has been modelled or rendered.
