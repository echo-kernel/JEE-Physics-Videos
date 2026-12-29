#!/usr/bin/env python3
"""Topic-to-video renderer: Gemini (optional) + Piper + Pillow + FFmpeg."""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "video_maker" / "work"
VOICE_DIR = WORK / "voices"
W, H = 3840, 2160
FPS = 24
VOICE_URLS = {
    "en": (
        "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx",
        "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx.json",
        "en_US-lessac-medium"
    ),
    "hi": (
        "https://huggingface.co/rhasspy/piper-voices/resolve/main/hi/hi_IN/rohan/medium/hi_IN-rohan-medium.onnx",
        "https://huggingface.co/rhasspy/piper-voices/resolve/main/hi/hi_IN/rohan/medium/hi_IN-rohan-medium.onnx.json",
        "hi_IN-rohan-medium"
    )
}


def run(cmd, **kwargs):
    print("+", " ".join(map(str, cmd)), flush=True)
    subprocess.run(list(map(str, cmd)), check=True, **kwargs)


def download(url: str, target: Path):
    if target.exists() and target.stat().st_size > 100_000:
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    request = urllib.request.Request(url, headers={"User-Agent": "CurioMotion-VideoMaker/1.0"})
    with urllib.request.urlopen(request, timeout=120) as response, target.open("wb") as out:
        shutil.copyfileobj(response, out)
    if target.stat().st_size < 100_000:
        raise RuntimeError(f"Voice download looks incomplete: {target}")


def gemini_script(topic: str, language: str, minutes: int, api_key: str) -> dict:
    lang = "Hindi" if language == "hi" else "English"
    prompt = f"""Create a clear, accurate educational documentary script about: {topic}.
Language: {lang}. Target spoken duration: {minutes} minutes.
Return ONLY valid JSON with this exact shape:
{{"title":"...","language":"{language}","sections":[{{"heading":"short heading","narration":"spoken paragraph","key_points":["point 1","point 2","point 3"],"visual":"short visual motif"}}]}}
Create 8 to 12 sections and enough narration for approximately {minutes} minutes (roughly {minutes*115} to {minutes*135} words in English; use natural equivalent pacing in Hindi).
Use simple explanations, accurate claims, smooth transitions, and a strong introduction and conclusion. Do not fabricate citations, exam questions, statistics, quotes or sources. Keep on-screen points concise. No markdown fences."""
    endpoint = "https://generativelanguage.googleapis.com/v1beta/models/gemini-helium:generateContent?key=" + urllib.parse.quote(api_key)
    payload = {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"temperature": 0.45, "responseMimeType": "application/json", "maxOutputTokens": 8192}}
    req = urllib.request.Request(endpoint, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=180) as response:
            data = json.loads(response.read().decode("utf-8"))
    except Exception as exc:
        raise RuntimeError(f"Gemini script generation failed: {exc}. Check GEMINI_API_KEY, quota and model availability.") from exc
    try:
        text = data["candidates"][0]["content"]["parts"][0]["text"]
        result = json.loads(text)
    except Exception as exc:
        raise RuntimeError(f"Gemini returned an invalid script structure: {exc}; response keys={list(data)}") from exc
    return result


def load_script(args) -> dict:
    if args.content_source == "ai":
        key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not key:
            raise RuntimeError("AI mode requires the repository Actions secret GEMINI_API_KEY. Use manual mode if you do not have one.")
        data = gemini_script(args.topic, args.language, args.duration, key)
    else:
        data = json.loads(Path(args.script).read_text(encoding="utf-8"))
        data["title"] = args.topic or data.get("title", "Untitled video")
        data["language"] = args.language
    sections = data.get("sections")
    if not isinstance(sections, list) or len(sections) < 3:
        raise ValueError("Script must contain at least three sections.")
    for index, section in enumerate(sections):
        if not isinstance(section.get("heading"), str) or not section.get("narration", "").strip():
            raise ValueError(f"Section {index + 1} needs heading and narration.")
        section["key_points"] = [str(x) for x in section.get("key_points", [])[:4]]
    return data


def font(path: str, size: int):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap(draw, text, face, max_width):
    words = str(text).split()
    lines, line = [], ""
    for word in words:
        candidate = (line + " " + word).strip()
        if draw.textbbox((0, 0), candidate, font=face)[2] <= max_width:
            line = candidate
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def make_slide(title: str, section: dict, index: int, total: int, language: str, output: Path):
    image = Image.new("RGB", (W, H), (8, 16, 34))
    px = image.load()
    # Subtle diagonal navy gradient; rendered once per scene.
    for y in range(H):
        blend = y / H
        color = (int(8 + 9 * blend), int(16 + 13 * blend), int(34 + 24 * blend))
        for x in range(W):
            px[x, y] = color
    draw = ImageDraw.Draw(image, "RGBA")
    # Accent rail and geometric motif.
    draw.rounded_rectangle((170, 150, 190, 2010), radius=10, fill=(47, 190, 178, 255))
    draw.ellipse((3040, -360, 4200, 800), outline=(66, 145, 180, 55), width=12)
    draw.ellipse((3220, -180, 4020, 620), outline=(66, 145, 180, 45), width=8)
    small = font("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 42)
    heading = font("/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf" if language == "hi" else "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 112)
    body = font("/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf" if language == "hi" else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 62)
    label = font("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
    draw.text((270, 170), f"CURIO MOTION  /  EXPLAINED  /  {index:02d}", font=small, fill=(115, 207, 205, 255))
    title_lines = wrap(draw, section["heading"], heading, 3000)
    y = 380
    for line in title_lines[:2]:
        draw.text((270, y), line, font=heading, fill=(245, 248, 252, 255), stroke_width=1)
        y += 145
    motif = str(section.get("visual", "KEY IDEA")).upper()[:64]
    draw.rounded_rectangle((275, y + 38, 1430, y + 120), radius=22, fill=(25, 93, 111, 210), outline=(72, 190, 180, 160), width=3)
    draw.text((315, y + 55), motif, font=label, fill=(143, 235, 220, 255))
    points = section.get("key_points", [])
    card_y = y + 210
    for n, point in enumerate(points[:4], start=1):
        top = card_y + (n - 1) * 245
        draw.rounded_rectangle((275, top, 3400, top + 190), radius=28, fill=(18, 36, 59, 235), outline=(66, 104, 137, 160), width=3)
        draw.ellipse((325, top + 60, 395, top + 130), fill=(43, 191, 173, 255))
        draw.text((345, top + 67), str(n), font=label, fill=(5, 27, 38, 255))
        lines = wrap(draw, point, body, 2850)
        text_y = top + 43
        for line in lines[:2]:
            draw.text((455, text_y), line, font=body, fill=(226, 235, 245, 255))
            text_y += 78
    # Footer progress.
    draw.text((275, 1980), title[:100], font=label, fill=(146, 163, 183, 255))
    draw.text((3330, 1980), f"{index:02d} / {total:02d}", font=label, fill=(146, 163, 183, 255))
    image.save(output, format="PNG", optimize=True)


def make_srt(sections, durations, target: Path):
    def stamp(seconds):
        ms = int(round(seconds * 1000))
        h, ms = divmod(ms, 3_600_000)
        m, ms = divmod(ms, 60_000)
        s, ms = divmod(ms, 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
    current, lines = 0.0, []
    cue = 1
    for section, duration in zip(sections, durations):
        sentences = re.split(r"(?<=[.!?।])\s+", section["narration"].strip())
        sentences = [x.strip() for x in sentences if x.strip()]
        if not sentences:
            continue
        weights = [max(1, len(x.split())) for x in sentences]
        total = sum(weights)
        for sentence, weight in zip(sentences, weights):
            span = duration * weight / total
            lines.extend([str(cue), f"{stamp(current)} --> {stamp(current + span)}", sentence, ""])
            current += span
            cue += 1
    target.write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--topic", default="")
    parser.add_argument("--language", choices=["en", "hi"], default="en")
    parser.add_argument("--duration", type=int, default=10)
    parser.add_argument("--resolution", choices=["4k", "1080p"], default="4k")
    parser.add_argument("--content-source", choices=["ai", "manual"], default="manual")
    parser.add_argument("--script", default=str(ROOT / "video_maker" / "video.json"))
    args = parser.parse_args()
    if args.duration < 1 or args.duration > 15:
        raise ValueError("Duration must be between 1 and 15 minutes on standard hosted runners.")
    if shutil.which("ffmpeg") is None or shutil.which("ffprobe") is None or shutil.which("piper") is None:
        raise RuntimeError("ffmpeg, ffprobe and piper must be installed.")
    data = load_script(args)
    WORK.mkdir(parents=True, exist_ok=True)
    VOICE_DIR.mkdir(parents=True, exist_ok=True)
    (WORK / "script.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    model_url, config_url, voice_name = VOICE_URLS[args.language]
    model = VOICE_DIR / f"{voice_name}.onnx"
    download(model_url, model)
    download(config_url, Path(str(model) + ".json"))
    width, height = (3840, 2160) if args.resolution == "4k" else (1920, 1080)
    global W, H
    W, H = width, height
    clips, audios, durations = [], [], []
    total = len(data["sections"])
    for i, section in enumerate(data["sections"], start=1):
        wav = WORK / f"voice_{i:02d}.wav"
        image = WORK / f"scene_{i:02d}.png"
        clip = WORK / f"scene_{i:02d}.mp4"
        print(f"[{i}/{total}] Synthesizing narration: {section['heading']}", flush=True)
        run(["piper", "--model", model, "--output_file", wav], input=section["narration"], text=True)
        probe = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", wav], text=True)
        seconds = float(probe.strip())
        durations.append(seconds)
        make_slide(data["title"], section, i, total, args.language, image)
        # Slow, restrained Ken Burns movement over a high-resolution designed frame.
        zoom = "zoompan=z='min(zoom+0.00012,1.055)':d=1:s=%dx%d:fps=%d,format=yuv420p" % (width, height, FPS)
        run(["ffmpeg", "-hide_banner", "-loglevel", "warning", "-y", "-loop", "1", "-framerate", str(FPS), "-i", image,
             "-t", f"{seconds:.3f}", "-vf", zoom, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "25", "-pix_fmt", "yuv420p", clip])
        clips.append(clip)
        audios.append(wav)
        print(f"  narration duration: {seconds:.1f}s", flush=True)
    video_list, audio_list = WORK / "video_concat.txt", WORK / "audio_concat.txt"
    video_list.write_text("".join(f"file '{p.as_posix()}'\n" for p in clips), encoding="utf-8")
    audio_list.write_text("".join(f"file '{p.as_posix()}'\n" for p in audios), encoding="utf-8")
    raw_video, raw_audio = WORK / "joined_video.mp4", WORK / "joined_audio.wav"
    run(["ffmpeg", "-hide_banner", "-loglevel", "warning", "-y", "-f", "concat", "-safe", "0", "-i", video_list, "-c", "copy", raw_video])
    run(["ffmpeg", "-hide_banner", "-loglevel", "warning", "-y", "-f", "concat", "-safe", "0", "-i", audio_list, "-c", "copy", raw_audio])
    spoken_seconds = sum(durations)
    target_seconds = args.duration * 60
    if spoken_seconds < target_seconds * 0.85 or spoken_seconds > target_seconds * 1.15:
        raise RuntimeError(f"Narration length is {spoken_seconds/60:.1f} min; target is {args.duration} min. Adjust the script length and rerun. The pipeline refuses to create a mostly-silent or heavily-truncated video.")
    subtitles = WORK / "subtitles.srt"
    make_srt(data["sections"], durations, subtitles)
    final = ROOT / "automated-video.mp4"
    # Keep the requested runtime exact: clone the last frame if visuals are short and pad audio with silence.
    run(["ffmpeg", "-hide_banner", "-y", "-i", raw_video, "-i", raw_audio,
         "-vf", f"tpad=stop_mode=clone:stop_duration={args.duration*60},scale={width}:{height}:flags=lanczos,format=yuv420p",
         "-af", f"apad,atrim=duration={args.duration*60}",
         "-t", str(args.duration*60), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "25",
         "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", final])
    probe = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,duration", "-show_entries", "format=duration,size", "-of", "json", final], text=True))
    video_stream = next((s for s in probe.get("streams", []) if s.get("codec_name") == "h264"), {})
    expected = (3840, 2160) if args.resolution == "4k" else (1920, 1080)
    if (video_stream.get("width"), video_stream.get("height")) != expected:
        raise RuntimeError(f"Resolution check failed: got {video_stream.get('width')}x{video_stream.get('height')}, expected {expected}")
    actual = float(probe["format"]["duration"])
    if abs(actual - args.duration * 60) > 1.2:
        raise RuntimeError(f"Duration check failed: {actual:.2f}s")
    shutil.copy2(subtitles, ROOT / "automated-video.srt")
    (ROOT / "video-report.json").write_text(json.dumps({
        "title": data["title"], "resolution": f"{width}x{height}", "fps": FPS,
        "target_duration_seconds": args.duration * 60, "actual_duration_seconds": actual,
        "video_bytes": final.stat().st_size, "voice": voice_name,
        "note": "Automated technical checks passed. Human review of visuals, narration, factual accuracy and subtitles is still required."
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(probe, indent=2))
    print(f"SUCCESS: {final} ({final.stat().st_size / (1024**2):.1f} MiB)", flush=True)


if __name__ == "__main__":
    main()
