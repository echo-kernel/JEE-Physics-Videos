# Connect AI Blender integration

This repository can run the MIT-licensed [Connect AI Blender](https://github.com/wonseokjung/connect-ai-blender) engine as a separate renderer. The upstream project is pinned to commit `de6c9f7ad94783e15ac686f1a2adfb20c56f1049` so a future upstream change cannot silently alter our workflow.

## What is integrated

- GitHub Actions workflow: **Actions → Connect AI Blender Video → Run workflow**.
- Select one of the upstream's four built-in example shots and choose draft or final quality.
- The workflow installs Blender, FFmpeg and Node.js, fetches the pinned upstream source, renders an MP4, checks that the file exists, probes its metadata and uploads it as an artifact.
- It does not touch the existing Manim, Piper, Cinematic Pipeline or Stopmo Studio workflows.

## Important distinction: example render vs. prompt-to-scene

The workflow renders a selected, pre-authored example. It does **not** turn an arbitrary text prompt into a new 3D scene by itself. For prompt-to-scene authoring, use Codex or another supported coding agent with the upstream skill and ask it to create a shot folder (`shot.json`, and `scene.py` when needed); then run the shot through the upstream CLI:

```bash
node bin/cli.mjs validate my-shot
node bin/cli.mjs render my-shot --draft
node bin/cli.mjs render my-shot
```

The upstream renderer creates the MP4 and a frame-check report. It is a shot/scene production engine, not a proven one-prompt 10-minute film generator. It does not generate fully rigged characters or sculpt new 3D models from scratch.

## Local prerequisites

- Node.js 18+
- Blender 4.2+ (upstream tested on Blender 5.2 LTS)
- FFmpeg for MP4 output

Run `node bin/cli.mjs doctor` after cloning the upstream repository. The GitHub Actions workflow uses Ubuntu's packaged Blender; its actual version is printed in the run log. If that version is incompatible or the download/package fails, the workflow will fail rather than claim a render succeeded.

## Licence and provenance

Connect AI Blender is MIT-licensed. Its README and NOTICE file identify third-party community projects and assets; inspect those notices and keep the generated source/asset credits with any adapted scene. This integration downloads the upstream repository at a fixed commit at run time instead of copying its code into this repository.
