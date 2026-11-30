import requests
from bs4 import BeautifulSoup
from ytmusicapi import YTMusic

URL = "https://appbrewery.github.io/bakeboard-hot-100"

date = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD: ")

response = requests.get(f"{URL}/{date}/")

soup = BeautifulSoup(response.text, "html.parser")
song_names = [tag.getText().strip() for tag in soup.select("h3.chart-entry__title")]

yt = YTMusic("browser.json")

playlist_name = f"{date} Billboard Top 100"
playlist_id = None
playlists = yt.get_library_playlists(limit=100)

for p in playlists:
    if p["title"] == playlist_name:
        playlist_id = p["playlistId"]
        break

if playlist_id:
    print("This playlist already exists")
else:
    playlist_id = yt.create_playlist(playlist_name, f"Playlist with the hottest songs from {date}", privacy_status="PRIVATE")
    print("Playlist created.")


for song in song_names:
    try:
        search_results = yt.search(song, filter="songs", limit=1)
        yt.add_playlist_items(playlist_id, [search_results[0]["videoId"]])
        print(f"Added: {song}")
    except Exception as e:
        print(f"!!!SKIPPED: {song} | Reason: {e}")

