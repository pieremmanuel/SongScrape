import spotipy
from spotipy.oauth2 import SpotifyOAuth

# Spotify credentials
SPOTIPY_CLIENT_ID = '7c564834d51b4a0981a250add838db77'
SPOTIPY_CLIENT_SECRET = 'e485668bea744b06a02095bbeccdee40'
SPOTIPY_REDIRECT_URI = 'http://127.0.0.1:8888'

scope = "user-library-read playlist-read-private"

# Authenticate
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=SPOTIPY_CLIENT_ID,
    client_secret=SPOTIPY_CLIENT_SECRET,
    redirect_uri=SPOTIPY_REDIRECT_URI,
    scope=scope
))

# Fetch saved tracks
def fetch_spotify_tracks():
    tracks = []
    results = sp.current_user_saved_tracks(limit=50)
    while results:
        for item in results['items']:
            track = item['track']
            tracks.append(f"{track['name']} {track['artists'][0]['name']}")
        results = sp.next(results) if results['next'] else None
    return tracks

# Example usage
spotify_tracks = fetch_spotify_tracks()
print("Tracks fetched from Spotify:", spotify_tracks)

print(len(spotify_tracks))
