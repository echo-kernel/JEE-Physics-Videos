# JEE Physics Videos

Free, GitHub-powered educational video generation for JEE Physics.

## First video: Simple Harmonic Motion (SHM)

This repository uses:
- [Manim Community Edition](https://github.com/ManimCommunity/manim) for mathematical animations.
- [GitHub Actions](https://docs.github.com/actions) to render the MP4 in the cloud.
- Microsoft Edge's Indian English neural voice via the community `edge-tts` package for narration (no API key; availability depends on the upstream free service).

## Generate the video

1. Open the **Actions** tab in this repository.
2. Select **Render JEE SHM lesson**.
3. Press **Run workflow**.
4. Wait for the workflow to finish.
5. Open the successful run and download the **JEE-SHM-Lesson** artifact.

A push to the main branch that changes the scene, narration, or workflow also triggers a render.

## What the lesson covers

1. What SHM means and the restoring-force condition.
2. The equation (a=-\omega^2x).
3. Displacement, velocity and acceleration relations.
4. Spring-mass oscillation and the displacement-time graph.
5. A worked JEE Main numerical.
6. A JEE Advanced checkpoint and recap.

## Free-tier note

The source code and tools are free/open source. Public-repository GitHub Actions are available without using a paid GitHub Actions plan, subject to GitHub's current fair-use and service limits. Voice generation uses a third-party free service and is not guaranteed to be unlimited or permanently available. No paid API key is configured.

## Local render

Install Manim Community Edition and FFmpeg, then run:

```bash
pip install -r requirements.txt
python scripts/generate_voice.py
manim -qm scenes/shm_lesson.py SHMLesson
```

Keep the generated `media/narration/` files in place while rendering.
