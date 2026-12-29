# CurioMotion Explains — JEE Video Course

A free, GitHub-powered video course for JEE Main and JEE Advanced. The first public video is a series introduction; the teaching sequence then begins with **Kinematics**.

## Course video standard
- Topic lessons target **10–15 minutes**, with separate videos for substantial subtopics.
- Class 11/12 and JEE depth: physical intuition, definitions, derivations, graphs, diagrams, worked examples, Main-level problem solving and Advanced enrichment where relevant.
- Difficult ideas are explained in simple language without skipping the mathematics.
- Actual PYQs are included only after checking the original paper and answer key. Each is tagged with exam, year, session and question reference. Original practice questions are never labelled PYQs.
- Equations and diagrams are revealed in sync with narration, not dumped onto one static page.
- One consistent offline Piper Ryan voice is used throughout.
- Lesson endings promote **@curiomotionexplains**.

## Video rendering
- Manim Community Edition creates mathematical animations.
- GitHub Actions renders videos in the cloud.
- Piper TTS creates offline narration.
- FFmpeg assembles audio/video output.

See [the 45-day launch and Kinematics plan](course/LAUNCH-45-DAY-PLAN.md) for the production sequence and lesson standards.

## Accuracy rule
No fabricated PYQ labels, year/session tags, answer keys or source references. If an official paper cannot be verified, use a clearly labelled original practice question instead.

## New video production standard

All new lessons follow [the cursor-led teaching and PYQ production standard](course/VIDEO-PRODUCTION-STANDARD.md): moving teaching cursor, progressive equation writing, concept-specific diagrams and graphs, and verified JEE Main PYQs. Rendering creates a review artifact only; YouTube upload is a separate manual step.

## Blender production skills

This repository includes the MIT-licensed [EL4CTEO Blender Agent Skills](https://github.com/EL4CTEO/blender-skills) as a pinned Git submodule at `vendor/blender-skills`. See [the integration guide](class10-3d/BLENDER-SKILLS.md) for setup, attribution and quality-control workflow. The submodule must be initialized separately with `git submodule update --init --recursive`.

## Connect AI Blender renderer

A separate workflow can render the upstream Connect AI Blender example scenes to MP4. See [the integration guide](docs/CONNECT-AI-BLENDER.md) and run **Actions → Connect AI Blender Video**. This workflow renders pre-authored examples; arbitrary prompt-to-scene creation still requires a supported coding agent to author a shot.

## Experimental dual 3D production engines

The repository now includes an experimental integration plan for [Cinematic Pipeline](https://github.com/Kitolochi/cinematic-pipeline) and [Stopmo Studio](https://github.com/bkrabach/stopmo-studio), pinned to reviewed upstream commits. See [the dual-pipeline architecture, compatibility limits and quality gates](docs/DUAL-3D-PIPELINE.md).

Run **Actions → Dual 3D Pipeline Source Checks → Run workflow** to test both pinned source projects. These checks validate source/tests and scene-script generation only; they do not yet render a Blender video or certify visual quality.
