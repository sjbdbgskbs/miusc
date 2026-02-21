
from shazamio import Shazam
import asyncio

class ShazamEngine:
    def __init__(self):
        self.shazam = Shazam()

    async def recognize(self, file_path):
        try:
            out = await self.shazam.recognize_song(file_path)
            if 'track' in out:
                track = out['track']
                return {
                    'title': track.get('title'),
                    'subtitle': track.get('subtitle'),
                    'artist': track.get('subtitle'),
                    'images': track.get('images', {}),
                    'share_url': track.get('share', {}).get('href'),
                    'key': track.get('key')
                }
            return None
        except Exception as e:
            print(f"Shazam error: {e}")
            return None
