# Imported 3D Animation Studio

This project includes the upstream repository as a Git submodule:

- Upstream: https://github.com/AsimAslah/AI-Cartoon-Studio
- Pinned upstream commit: `ea6f66bbd5c069dfd0a40da883fcdac7b258866d`
- License: MIT (upstream `LICENSE` is included in the submodule)
- Imported path: `video_maker/3d-studio/`

The upstream project provides a local-first Blender/Python/FastAPI 3D cartoon studio, editable storyboards, procedural Blender scenes, a timeline editor, and FFmpeg exports independently validated at 720p and 1080p. Its README reports one technically verified short AI-video MP4, while explicitly documenting visual limitations and unfinished features. It is not a guarantee of arbitrary prompt-to-cinematic-video generation.

## Get the source

Clone this repository with submodules enabled:

```bash
git clone --recurse-submodules https://github.com/echo-kernel/JEE-Physics-Videos.git
```

If already cloned:

```bash
git submodule update --init --recursive
```

## Run the upstream local studio

The upstream README documents Windows 11, Python 3.10+, Blender 4.2+/5.x, FFmpeg and FFprobe as its tested desktop environment. Follow its full instructions at `video_maker/3d-studio/README.md`. The studio UI is not deployed by GitHub Pages or the render workflow.

## Render a genuine 3D demo from GitHub Actions

Open **Actions → 3D Cartoon Demo Render → Run workflow**. Choose 720p or 1080p. This workflow renders the upstream procedural fox-and-forest demo for 10 seconds using Blender EEVEE and uploads an MP4 plus the editable .blend and preview PNG.

This is a short verification/demo render, not a finished 10-minute story. The upstream demo scene is intentionally simple and the workflow does not claim photorealism. CPU render speed varies; 1080p takes longer than 720p. The workflow does not use a GPU.

## Attribution and license

The upstream source remains attributed to AsimAslah and is included as a submodule rather than copied without history. Preserve the upstream MIT license and copyright notice when redistributing. This repository's additions do not change the license of the upstream project.
