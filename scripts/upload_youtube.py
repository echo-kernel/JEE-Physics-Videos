import os
from pathlib import Path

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

title = os.environ.get("VIDEO_TITLE", "JEE Physics | Motion Basics")
description = os.environ.get(
    "VIDEO_DESCRIPTION",
    "JEE Physics lesson: Motion Basics. Educational content for JEE Main and Advanced preparation.",
)
body = {
    "snippet": {
        "title": title[:100],
        "description": description,
        "categoryId": "27",
        "tags": ["JEE", "JEE Main", "JEE Advanced", "Physics", "Motion Basics"],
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
