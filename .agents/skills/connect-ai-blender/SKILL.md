---
name: connect-ai-blender
description: Create and render code-driven 3D Blender videos in this repository using the pinned Connect AI Blender engine. Use when the user asks for a 3D scene, cinematic shot, product film, motion graphics, or Blender MP4.
---

# Connect AI Blender skill for this repository

Use the MIT-licensed upstream engine pinned in `docs/CONNECT-AI-BLENDER.md`.

## Setup

1. Check Node.js, Blender and FFmpeg are installed.
2. Clone the pinned upstream revision into a temporary working directory (do not copy unknown third-party assets into the repository):
   `git clone https://github.com/wonseokjung/connect-ai-blender.git /tmp/connect-ai-blender`
   `git -C /tmp/connect-ai-blender checkout de6c9f7ad94783e15ac686f1a2adfb20c56f1049`
3. Run `node /tmp/connect-ai-blender/bin/cli.mjs doctor` and stop if a required dependency is missing.

## Create a scene

1. Read the upstream `skill/SKILL.md`, then run `find "<user's scene description>"` and inspect the best matching examples and licensed recipes.
2. Create a new shot under `connect-ai-shots/<short-name>/shot.json`. Use a `scene.py` only when recipe composition is insufficient.
3. Use licensed code/assets only. Preserve attribution and include source/licence notes for any adapted community work or asset.
4. Validate before rendering:
   `node /tmp/connect-ai-blender/bin/cli.mjs validate connect-ai-shots/<short-name>`
5. Render a draft first:
   `node /tmp/connect-ai-blender/bin/cli.mjs render connect-ai-shots/<short-name> --draft`
6. Inspect the generated contact sheet and report. Fix framing, black frames, clipping, timing and visual defects before final rendering.
7. Render final only after draft review:
   `node /tmp/connect-ai-blender/bin/cli.mjs render connect-ai-shots/<short-name>`

## Output and limits

- Keep shot source files in the repository; keep large generated renders out of Git and use GitHub Actions artifacts.
- For a multi-shot lesson, build separate short shots and assemble them with FFmpeg; do not pretend one short shot is a complete 10-minute film.
- This engine renders existing or code-authored Blender scenes. It does not automatically sculpt original 3D characters, create production-ready rigs, or guarantee a polished long-form film from one sentence.
- Never claim a render succeeded unless the MP4 exists, `ffprobe` can read it, and the upstream frame-check report passes. Report exact resolution, duration and any remaining visual limitations.
