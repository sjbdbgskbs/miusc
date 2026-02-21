
import requests
from bs4 import BeautifulSoup
import urllib.parse

class LyricsEngine:
    def __init__(self):
        self.base_url = "https://www.musixmatch.com/search/"

    async def get_lyrics(self, query):
        try:
            # Using Musixmatch via scraping (as a free alternative)
            search_url = f"{self.base_url}{urllib.parse.quote(query)}"
            headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
            
            response = requests.get(search_url, headers=headers)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Find the first song link
            song_link = soup.find('a', class_='title')
            if not song_link:
                return None
            
            song_url = f"https://www.musixmatch.com{song_link['href']}"
            song_response = requests.get(song_url, headers=headers)
            song_soup = BeautifulSoup(song_response.text, 'html.parser')
            
            # Extract lyrics
            lyrics_elements = song_soup.find_all('p', class_='mxm-lyrics__content')
            if not lyrics_elements:
                return None
                
            lyrics = "\n".join([el.get_text() for el in lyrics_elements])
            return lyrics
        except Exception as e:
            print(f"Lyrics error: {e}")
            return None
