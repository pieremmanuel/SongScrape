# SongScrape

SongScrape is a tool to fetch tracks from Spotify and add them to a YouTube playlist automatically.  
It uses the Spotify Web API and the YouTube Data API.

---

## 🚀 Features
- Extract songs from Spotify playlists
- Add them directly to a YouTube playlist
- Prevent duplicates using a local JSON cache
- Environment-based configuration for security

---

## 🔑 Setup Instructions

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/SongScrape.git
cd SongScrape
```

### 2. Create a virtual environment (optional but recommended)
```bash
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
- Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```
- Fill in your API keys in `.env`:
```env
SPOTIPY_CLIENT_ID=your_spotify_client_id
SPOTIPY_CLIENT_SECRET=your_spotify_client_secret
GOOGLE_CLIENT_CONFIG_PATH=client_secret.json
YOUTUBE_TOKEN_PATH=.cache/youtube_token.pickle
```

### 5. Provide Google credentials
- Place your Google OAuth client file (`client_secret.json`) in the project root,  
  or set its path in `.env`.

### 6. Run the app
```bash
python app.py
```

---

## 🗂 Cache & Local Files

- The project uses a JSON cache (`playlist_cache.json`) to track songs already added.  
- This file is ignored by Git (not uploaded).  
- If you want to use caching, start with the example:
  ```bash
  cp playlist_cache.example.json playlist_cache.json
  ```

---

## 🔒 Security Notes
- **Never commit your real API keys** — always use `.env`.
- `.env`, `client_secret.json`, and token/cache files are **ignored by Git**.
- A `.env.example` and `playlist_cache.example.json` are provided for setup guidance.

---

## 🤝 Contributing
1. Fork the repo  
2. Create a new branch  
3. Submit a pull request

---

## 📜 License
MIT
