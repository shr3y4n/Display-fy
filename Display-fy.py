import spotipy
from spotipy.oauth2 import SpotifyOAuth
import lyricsgenius
from flask import Flask
import threading
import time

# ================== CONFIG ==================

SPOTIFY_CLIENT_ID = "4dc1c80908604f88a4957fffc414d974"
SPOTIFY_CLIENT_SECRET = "a81a7e0f470e4af595abb8aff0ce4180"
GENIUS_API_KEY = "BP2q993hKXwf2kZk3BThOCu1hv_2QtJrrN6RJa3IJOPMbMnWKq2BIkVxgBpvCTn-"

OFFSET = -500   # tweak this for sync (ms)

# ============================================

# Spotify setup
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=SPOTIFY_CLIENT_ID,
    client_secret=SPOTIFY_CLIENT_SECRET,
    redirect_uri="http://127.0.0.1:8888/callback",
    scope="user-read-playback-state"
))

# Genius setup
genius = lyricsgenius.Genius(GENIUS_API_KEY)

# Globals
current_song = ""
lyrics_lines = []
current_line = ""

# ================== FUNCTIONS ==================

def fetch_lyrics(song, artist):
    try:
        song_data = genius.search_song(song, artist)
        text = song_data.lyrics

        # clean lyrics
        lines = text.split("\n")
        clean = [l.strip() for l in lines if l.strip() != "" and "[" not in l]

        return clean
    except:
        return ["Lyrics not found"]

# ===============================================

def update_loop():
    global current_song, lyrics_lines, current_line

    while True:
        try:
            playback = sp.current_playback()

            if playback and playback['is_playing']:
                song = playback['item']['name']
                artist = playback['item']['artists'][0]['name']
                progress = playback['progress_ms']
                duration = playback['item']['duration_ms']

                # NEW SONG DETECTED
                if song != current_song:
                    print("Now playing:", song, "-", artist)
                    lyrics_lines = fetch_lyrics(song, artist)
                    current_song = song

                # SYNC LOGIC
                if lyrics_lines:
                    progress = progress + OFFSET

                    avg_time = duration / len(lyrics_lines)
                    index = int(progress / avg_time)

                    if index < 0:
                        index = 0
                    if index >= len(lyrics_lines):
                        index = len(lyrics_lines) - 1

                    current_line = lyrics_lines[index]

                    print("LINE:", current_line)

        except Exception as e:
            print("Error:", e)

        time.sleep(0.3)

# ===============================================

# Flask server
app = Flask(__name__)

@app.route('/line')
def line():
    return current_line

# ===============================================

# Run both threads
threading.Thread(target=update_loop, daemon=True).start()
app.run(host='0.0.0.0', port=5000)
