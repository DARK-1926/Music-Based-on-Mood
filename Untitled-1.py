import spotipy #For songs
from spotipy.oauth2 import SpotifyClientCredentials #Authenticatiion
import key #Seperate File for Keys
from textblob import TextBlob #Sentiment Analyzer
from colorama import Fore, Style  #colour printitng
import random #Random Selection of song
import csv # Storing the resulted song

# Setup client credentials
sp = spotipy.Spotify(
    auth_manager=SpotifyClientCredentials(
        client_id=key.id(),
        client_secret=key.secret()
    )
)

#Pre-defined words
def keyword_override(sentence):
    sentence = sentence.lower()
    if any(word in sentence for word in ["awesome", "fun", "amazing", "yay"]):
        return "excited"
    elif any(word in sentence for word in ["terrible", "hate", "angry", "furious"]):
        return "angry"
    return None

#Mood Detection
def analyze_mood(sentence):
    kw = keyword_override(sentence)
    if kw:
        return kw

    blob = TextBlob(sentence)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    if polarity >= 0.5 and subjectivity >= 0.5:
        return "excited"
    elif polarity > 0.2:
        return "happy"
    elif polarity < -0.5:
        return "angry"
    elif polarity < -0.2:
        return "sad"
    else:
        return "neutral"

#Popular keyword according to mood
def recommend_songs(mood):
    mood_to_query = {
        "happy": "feel good hits",
        "sad": "melancholy acoustic",
        "neutral": "chill lofi",
        "angry": "intense beats",
        "excited": "party anthems"
    }
    print(mood_to_query.get(mood, "mood booster"))
    return mood_to_query.get(mood, "mood booster")

#Using api to get request in json form
def get_tracks_by_query(query, limit=25):
    recent = get_recent_tracks()
    recent_set = set((name.lower(), artist.lower()) for name, artist in recent)

    results = sp.search(q=query, type="track", limit=limit)
    tracks = results["tracks"]["items"]

    # Sort by global popularity
    sorted_tracks = sorted(
        tracks,
        key=lambda t: t.get("popularity", 0),
        reverse=True
    )

    fresh_tracks = []
    for track in sorted_tracks:
        name = track["name"]
        artists = ", ".join(a["name"] for a in track["artists"])
        key = (name.lower(), artists.lower())

        if key not in recent_set:
            fresh_tracks.append((track, name, artists))
            if len(fresh_tracks) == 5:
                break

    return fresh_tracks


#Storing in file
def save_to_history(track_name, artist_name):
    with open("history.csv", "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([track_name, artist_name])

#Avoid Duplication
def get_recent_tracks():
    try:
        with open("history.csv", "r", encoding="utf-8") as file:
            rows = list(csv.reader(file))
            return rows[-10:] if len(rows) > 10 else rows
    except FileNotFoundError:
        return []

    # Random sample of top unique tracks
    return random.sample(unique_tracks, k=min(5, len(unique_tracks)))

#Printing Songs
def main():
    mood = analyze_mood(input("How was your day: ").strip().lower())
    print(Fore.GREEN + f"Detected mood: {mood}" + Style.RESET_ALL)
    keyword=recommend_songs(mood)
    fresh_tracks = get_tracks_by_query(keyword)

    if not fresh_tracks:
        print(Fore.RED + "No fresh tracks found for this mood." + Style.RESET_ALL)
        return

    for track, name, artist_name in fresh_tracks:
        print(Fore.LIGHTMAGENTA_EX + f"🎵 {name}" + Style.RESET_ALL, f"by {artist_name}")
        print(f"→ {track['external_urls']['spotify']}\n")
        save_to_history(name, artist_name)

if __name__ == "__main__":
    main()
