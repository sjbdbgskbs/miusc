
import os
import asyncio
import yt_dlp
from mutagen.id3 import ID3, APIC, TIT2, TPE1, TALB
from mutagen.mp3 import MP3
import requests
import json

class DownloadEngine:
    def __init__(self, download_dir="/app/downloads"):
        self.download_dir = download_dir
        if not os.path.exists(download_dir):
            os.makedirs(download_dir)

    def get_ydl_opts(self, quality="320k", output_path="%(title)s.%(ext)s"):
        bitrate = "320" if quality == "320k" else "128"
        return {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': bitrate,
            }, {
                'key': 'EmbedThumbnail',
            }, {
                'key': 'FFmpegMetadata',
            }],
            'outtmpl': os.path.join(self.download_dir, output_path),
            'quiet': True,
            'no_warnings': True,
            'writethumbnail': True,
        }

    async def download_from_link(self, link, quality="320k"):
        try:
            ydl_opts = self.get_ydl_opts(quality)
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = await asyncio.to_thread(ydl.extract_info, link, download=True)
                if 'entries' in info:
                    # It's a playlist or album
                    files = []
                    for entry in info['entries']:
                        filename = ydl.prepare_filename(entry).rsplit('.', 1)[0] + ".mp3"
                        files.append({
                            'path': filename,
                            'title': entry.get('title', 'Unknown'),
                            'performer': entry.get('artist', 'Unknown'),
                            'duration': entry.get('duration', 0)
                        })
                    return files
                else:
                    filename = ydl.prepare_filename(info).rsplit('.', 1)[0] + ".mp3"
                    return [{
                        'path': filename,
                        'title': info.get('title', 'Unknown'),
                        'performer': info.get('artist', 'Unknown'),
                        'duration': info.get('duration', 0)
                    }]
        except Exception as e:
            print(f"Download error: {e}")
            return None

    async def search_and_download(self, query, quality="320k"):
        search_query = f"ytsearch1:{query}"
        return await self.download_from_link(search_query, quality)

    async def search_songs(self, query, limit=5):
        try:
            ydl_opts = {'quiet': True, 'no_warnings': True, 'extract_flat': True}
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = await asyncio.to_thread(ydl.extract_info, f"ytsearch{limit}:{query}", download=False)
                results = []
                for entry in info.get('entries', []):
                    results.append({
                        'id': entry.get('id'),
                        'title': entry.get('title'),
                        'url': f"https://www.youtube.com/watch?v={entry.get('id')}",
                        'duration': entry.get('duration'),
                        'uploader': entry.get('uploader')
                    })
                return results
        except Exception as e:
            print(f"Search error: {e}")
            return []

    def cleanup(self, file_path):
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
            # Also cleanup thumbnail if exists
            thumb_path = file_path.rsplit('.', 1)[0] + ".jpg"
            if os.path.exists(thumb_path):
                os.remove(thumb_path)
        except Exception as e:
            print(f"Cleanup error: {e}")
