import spotipy
from spotipy.oauth2 import SpotifyOAuth
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import os
import pickle
import logging
import json
from dotenv import load_dotenv

# Logging setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

# Spotify credentials
SPOTIPY_CLIENT_ID = os.getenv('SPOTIPY_CLIENT_ID')
SPOTIPY_CLIENT_SECRET = os.getenv('SPOTIPY_CLIENT_SECRET')
SPOTIPY_REDIRECT_URI = 'http://127.0.0.1:8888'

SPOTIFY_SCOPE = "user-library-read playlist-read-private"
YOUTUBE_SCOPE = ["https://www.googleapis.com/auth/youtube"]

# Progress file to track processed tracks
PROGRESS_FILE = "processed_tracks.json"


# Helper functions for tracking progress
def load_processed_tracks():
    """Load already processed tracks from the progress file."""
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, "r") as f:
            return json.load(f)
    return []


def save_processed_track(track):
    """Save a track to the progress file after it's processed."""
    processed_tracks = load_processed_tracks()
    processed_tracks.append(track)
    with open(PROGRESS_FILE, "w") as f:
        json.dump(processed_tracks, f)


# Authenticate with Spotify
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=SPOTIPY_CLIENT_ID,
    client_secret=SPOTIPY_CLIENT_SECRET,
    redirect_uri=SPOTIPY_REDIRECT_URI,
    scope=SPOTIFY_SCOPE
))


def fetch_spotify_tracks():
    """Fetch liked tracks from Spotify."""
    tracks = []
    results = sp.current_user_saved_tracks(limit=50)
    while results:
        for item in results['items']:
            track = item['track']
            tracks.append(f"{track['name']} {track['artists'][0]['name']}")
        results = sp.next(results) if results['next'] else None
    return tracks


# Authenticate with YouTube
def authenticate_youtube():
    creds = None
    if os.path.exists(os.getenv('YOUTUBE_TOKEN_PATH', '.cache/youtube_token.pickle')):
        with open(os.getenv('YOUTUBE_TOKEN_PATH', '.cache/youtube_token.pickle'), "rb") as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(os.getenv('GOOGLE_CLIENT_CONFIG_PATH', 'client_secret.json'), YOUTUBE_SCOPE)
        creds = flow.run_local_server(port=8888)
        with open(os.getenv('YOUTUBE_TOKEN_PATH', '.cache/youtube_token.pickle'), "wb") as token:
            pickle.dump(creds, token)

    return build("youtube", "v3", credentials=creds)


youtube = authenticate_youtube()


def search_youtube(query):
    """Search for a video on YouTube."""
    try:
        response = youtube.search().list(
            q=query,
            part='snippet',
            maxResults=1,
            type='video'
        ).execute()
        return response['items'][0]['id']['videoId'] if response['items'] else None
    except Exception as e:
        logger.error(f"Error searching YouTube for '{query}': {e}")
        return None


def create_youtube_playlist(title, description=""):
    """Create a YouTube playlist."""
    try:
        response = youtube.playlists().insert(
            part="snippet,status",
            body={
                "snippet": {"title": title, "description": description},
                "status": {"privacyStatus": "private"}
            }
        ).execute()
        return response['id']
    except Exception as e:
        logger.error(f"Error creating YouTube playlist: {e}")
        return None


def add_video_to_playlist(playlist_id, video_id):
    """Add a video to a YouTube playlist."""
    try:
        youtube.playlistItems().insert(
            part="snippet",
            body={
                "snippet": {
                    "playlistId": playlist_id,
                    "resourceId": {"kind": "youtube#video", "videoId": video_id}
                }
            }
        ).execute()
    except Exception as e:
        logger.error(f"Error adding video '{video_id}' to playlist '{playlist_id}': {e}")


# Main Script
if __name__ == "__main__":
    logger.info("Fetching tracks from Spotify...")
    spotify_tracks = fetch_spotify_tracks()
    logger.info(f"Fetched {len(spotify_tracks)} tracks.")

    processed_tracks = load_processed_tracks()
    logger.info(f"Found {len(processed_tracks)} already processed tracks.")

    # Reuse existing playlist or create a new one
    playlist_id = None
    if not processed_tracks:
        playlist_id = create_youtube_playlist("My Spotify Songs")
        if playlist_id:
            logger.info("Created YouTube playlist.")
    else:
        playlist_id = "PL8Df2VkBSX2O3B79tgXofz5S4yI53maHO"  # Replace with your actual playlist ID

    for track in spotify_tracks:
        if track in processed_tracks:
            logger.info(f"Skipping already processed track: {track}")
            continue

        video_id = search_youtube(track)
        if video_id:
            add_video_to_playlist(playlist_id, video_id)
            save_processed_track(track)
            logger.info(f"Added '{track}' to YouTube playlist.")
