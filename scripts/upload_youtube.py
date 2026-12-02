import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageFilter
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

VIDEO_DIR = Path("downloaded-video")
videos = list(VIDEO_DIR.rglob("*.mp4"))
if len(videos) != 1:
    raise SystemExit(f"Expected exactly one MP4 in artifact, found {len(videos)}")
video_path = videos[0]

client_id = os.environ["YOUTUBE_CLIENT_ID"]
client_secret = os.environ["YOUTUBE_CLIENT_SECRET"]
refresh_token = os.environ["YOUTUBE_REFRESH_TOKEN"]
privacy = os.environ.get("VIDEO_PRIVACY", "private")
if privacy not in {"private", "unlisted", "public"}:
    raise SystemExit("Invalid VIDEO_PRIVACY")

credentials = Credentials(
    token=None,
    refresh_token=refresh_token,
    token_uri="https://oauth2.googleapis.com/token",
    client_id=client_id,
    client_secret=client_secret,
    scopes=["https://www.googleapis.com/auth/youtube.upload"],
)
credentials.refresh(Request())
youtube = build("youtube", "v3", credentials=credentials)

title = os.environ.get("VIDEO_TITLE") or video_path.stem.replace("-", " ")
description = os.environ.get(
    "VIDEO_DESCRIPTION",
    "JEE Physics lesson for JEE Main and JEE Advanced. Follow @curiomotionexplains.",
)
tags = [x.strip() for x in os.environ.get(
    "VIDEO_TAGS", "JEE,JEE Main,JEE Advanced,Physics,CurioMotion Explains"
).split(",") if x.strip()]

body = {
    "snippet": {
        "title": title[:100],
        "description": description,
        "categoryId": "27",
        "tags": tags[:500],
    },
    "status": {
        "privacyStatus": privacy,
        "selfDeclaredMadeForKids": False,
    },
}
media = MediaFileUpload(str(video_path), mimetype="video/mp4", resumable=True)
request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)
response = None
while response is None:
    status, response = request.next_chunk()
    if status:
        print(f"Upload progress: {int(status.progress() * 100)}%")

video_id = response["id"]
print(f"Upload complete. Video ID: {video_id}")
print(f"Privacy: {privacy}")
print(f"YouTube URL: https://www.youtube.com/watch?v={video_id}")

# Create a topic-specific 1280x720 thumbnail and attach it to this video.
try:
    width, height = 1280, 720
    base = Image.new("RGB", (width, height))
    pixels = base.load()
    for y in range(height):
        for x in range(width):
            t = x / width
            pixels[x, y] = (int(7 + 5*t), int(13 + 13*t), int(31 + 27*t))

    glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((790, 90, 1370, 670), fill=(38, 206, 219, 70))
    gd.ellipse((900, 180, 1260, 540), fill=(63, 104, 255, 60))
    glow = glow.filter(ImageFilter.GaussianBlur(75))
    base = Image.alpha_composite(base.convert("RGBA"), glow)
    draw = ImageDraw.Draw(base)

    # Subtle technical grid and orbital rings.
    for x in range(0, width, 64):
        draw.line((x, 0, x, height), fill=(75, 112, 155, 24), width=1)
    for y in range(0, height, 64):
        draw.line((0, y, width, y), fill=(75, 112, 155, 24), width=1)
    draw.ellipse((825, 125, 1255, 555), outline=(54, 228, 224, 210), width=5)
    draw.ellipse((880, 180, 1200, 500), outline=(255, 200, 87, 180), width=3)
    draw.arc((770, 105, 1300, 635), start=205, end=335, fill=(61, 120, 255, 240), width=8)

    font_dir = "/usr/share/fonts/truetype/dejavu"
    def font(name, size):
        return ImageFont.truetype(f"{font_dir}/{name}", size)

    bold = "DejaVuSans-Bold.ttf"
    regular = "DejaVuSans.ttf"
    draw.rounded_rectangle((66, 58, 440, 120), radius=22, fill=(24, 45, 74, 235), outline=(54, 228, 224, 180), width=2)
    draw.text((91, 72), "CURIOMOTION EXPLAINS", font=font(bold, 25), fill=(244, 247, 255, 255))

    thumb_title = os.environ.get("THUMBNAIL_TITLE", "JEE PHYSICS")
    thumb_subtitle = os.environ.get("THUMBNAIL_SUBTITLE", "MAIN + ADVANCED")
    formula = os.environ.get("THUMBNAIL_FORMULA", "CONCEPTS  •  VISUALS  •  PYQs")
    draw.text((72, 225), thumb_title, font=font(bold, 66), fill=(255, 255, 255, 255), stroke_width=2, stroke_fill=(5, 12, 28, 255))
    draw.rounded_rectangle((72, 325, 665, 397), radius=15, fill=(255, 200, 87, 245))
    draw.text((95, 337), thumb_subtitle, font=font(bold, 36), fill=(8, 17, 36, 255))
    draw.text((78, 445), formula, font=font(regular, 25), fill=(115, 239, 235, 255))
    draw.text((80, 625), "@curiomotionexplains", font=font(bold, 22), fill=(196, 210, 232, 255))

    thumb_path = Path("output/youtube-thumbnail.jpg")
    thumb_path.parent.mkdir(parents=True, exist_ok=True)
    base.convert("RGB").save(thumb_path, "JPEG", quality=91, optimize=True)
    youtube.thumbnails().set(
        videoId=video_id,
        media_body=MediaFileUpload(str(thumb_path), mimetype="image/jpeg"),
    ).execute()
    print(f"Custom thumbnail attached: {thumb_path}")
except Exception as exc:
    print(f"WARNING: Video uploaded, but custom thumbnail could not be attached: {exc}")
