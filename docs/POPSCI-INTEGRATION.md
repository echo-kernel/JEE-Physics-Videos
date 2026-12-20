# Popsci 3D Explainer integration

This repository vendors the upstream Popsci 3D Explainer as a pinned Git submodule.

- Upstream: https://github.com/L-Trunks/popsci-3d-explainer
- Pinned upstream commit: ebe86e5cb951a33b7e5a848213c7a9cf9a8cbfd8
- Upstream license: code is MIT; documentation and images are CC BY 4.0. Preserve the upstream LICENSE and attribution when redistributing.
- Local integration status: source pinned only. The existing dam workflow is intentionally unchanged and does not yet invoke this engine.

## Why it is not wired into the existing dam workflow yet

The current dam workflow is a 50-way Ubuntu Actions render of one Blender scene. Popsci is a different production pipeline: narration-first timing, word alignment, shot-specific Blender scripts, chapter graphics, audio mixing, and multi-stage visual QA. It expects Blender 4.5+, Python 3.10+, FFmpeg/ffprobe, and substantial temporary frame storage (the upstream README estimates about 32 GB for a 20-minute film). Simply swapping its scripts into the old workflow would not create a valid film and could exhaust GitHub-hosted runner disk.

## Safe checkout

Clone this repository with submodules:

```bash
git clone --recurse-submodules https://github.com/echo-kernel/JEE-Physics-Videos.git
```

If already cloned:

```bash
git submodule update --init --recursive
```

## Next integration stage

1. Create a dedicated dam pilot project from the upstream templates.
2. Port the dam narration and build purpose-made reservoir, spillway, penstock, turbine, generator, and transmission shots.
3. Run the upstream script/audio/beat checks.
4. Render only a short opening sample and inspect actual frames/video before allowing a full render.
5. Keep the existing dam workflow and artifacts available until the pilot passes human visual review.

No YouTube upload is part of this integration.
