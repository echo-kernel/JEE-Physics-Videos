# Automated 4K Video Maker

A topic-to-MP4 production pipeline for GitHub Actions. It generates a structured lesson script with Gemini (optional API key), creates offline narration with Piper, renders animated 4K scene cards, adds subtitles, and assembles an H.264/AAC MP4 with FFmpeg.

## Important honesty notes

- The renderer is a **motion-graphics / explainer-video maker**, not a text-to-cinematic-footage model. It produces designed 4K scene cards with slow camera motion, section titles, key points and narrated explanation. It does not invent photorealistic footage or 3D scenes.
- 4K means 3840×2160 output pixels. It does not imply 4K source footage.
- GitHub-hosted runners use CPU rendering here; no GPU is requested. A 10-minute 4K encode can take a long time and may hit the 6-hour job limit, depending on runner load and scene count.
- Large 4K MP4 artifacts can exceed free Actions storage/retention allowances. Artifact retention is set to one day.
- Gemini script generation needs a `GEMINI_API_KEY` repository Actions secret and is subject to the provider's model availability, rate limits and free-tier quota. No API key is committed. Manual JSON mode works without Gemini.
- The workflow only creates a review artifact. It does **not** upload to YouTube or publish anything.

## Run from a phone

1. Open the repository's **Actions** tab.
2. Select **Automated 4K Video Maker** → **Run workflow**.
3. Enter the topic, duration and language.
4. For AI script generation, add a repository Actions secret named `GEMINI_API_KEY`. Choose `ai` as content source.
5. Without an API key, choose `manual` and edit `video_maker/video.json` first.
6. Download the artifact named `automated-video-review` after the run completes.

## Manual script format

`video_maker/video.json` contains a small example. Each section has:
- `heading`: short scene title
- `narration`: complete spoken paragraph
- `key_points`: up to four concise on-screen points
- `visual`: optional short visual cue (displayed as a scene motif label)

For a 10-minute lesson, aim for roughly 1,000–1,300 English words or a comparable spoken length in the selected language. Actual runtime is padded or trimmed to the requested duration.

## Quality checks

The pipeline validates JSON, creates narration, checks all audio files, probes the final MP4 with ffprobe, and asserts the requested dimensions and duration. These automated checks do not replace listening to the narration or visually reviewing the complete video.


## Imported 3D animation system

A licensed upstream Blender studio is included at `3d-studio/` as a Git submodule. See [3D_STUDIO_UPSTREAM.md](3D_STUDIO_UPSTREAM.md) for attribution, license, desktop setup and submodule checkout instructions. Use the **3D Cartoon Demo Render** GitHub Actions workflow to produce a 10-second 720p or 1080p Blender animation artifact.
