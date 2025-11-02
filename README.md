# 🎵 Mood-Based Music Suggester 🎧

A Python CLI app that suggests **Spotify songs based on your mood**, using NLP sentiment analysis and the Spotify Web API.

> Built as a final project for CS50P by Mohit Kumar  
> Languages used: Python

---

## ✨ Features

- 🧠 Detects your mood using sentiment analysis
- 🎶 Recommends globally trending songs based on mood
- 🔁 Avoids repeating recently played songs (CSV-based memory)
- 🎨 Color-coded CLI using `colorama`

---
At time, where we just want to plug in our earphones, close our eyes, and let the music match our mood. But the problem is, picking the right song based on how you're feeling can be... weirdly annoying. That’s where this project was born — a Python CLI app that suggests Spotify songs based on how your day went, using simple sentiment analysis and Spotify’s Web API.

So basically, you type in how your day was (literally just a sentence), and it replies with songs that match your emotional vibe. Not just random songs — trending, fresh ones that you haven’t heard before (or at least not recently).

🧠 How It Works
At its core, this project combines Natural Language Processing (NLP) and API integration to give you personalized music recommendations. Here’s the breakdown:

🧠 Mood Detection:
I used TextBlob (lightweight NLP) to analyze the polarity and subjectivity of the sentence you type in. For example:

“I had an amazing day!” → happy

“I’m just tired and confused” → neutral

“Ugh I hate everything” → angry

I also improved the basic sentiment logic with some custom thresholds and keyword fallbacks to make it more realistic (TextBlob isn’t perfect, but it gets the job done for now).

🎯 Mood-to-Music Mapping:
Depending on the detected mood, I convert that into a search query. Like:

happy → "feel good hits"

sad → "melancholy acoustic"

excited → "party anthems"

neutral → "chill lofi"

🎵 Spotify API Integration (using Spotipy):
The app uses the spotipy module to access Spotify’s huge library. It searches for tracks matching the mood query and sorts them by popularity (so you're getting globally trending music, not random stuff).

🔁 History & Non-Repetition (CSV Memory):
One thing that bugged me with other similar projects was that the same few songs kept showing up. So I built a memory system using a simple CSV file (history.csv) that stores the last 10 songs you were recommended — and filters them out from the next results. That way, you keep discovering new music.

🎯 Why I Built This
This project isn’t about building the next Spotify. It’s about understanding how to use APIs, apply real-world logic, and create something that feels a little intelligent and fun. For me, this was a real learning moment: combining Python with real-time APIs, improving logic using basic NLP, and making sure the app gives a better experience with each interaction.

It's also one of the few Python projects I’ve built where I actually feel it’s usable — something I'd share with friends

🧩 What I Learned
How Spotify’s API works, and how spotipy simplifies the madness (gave me hard times decoding it)

How to apply NLP for emotion detection (and where it sucks 😅)

How to structure a CLI app with reusable functions

Importance of edge case handling (e.g., duplicate tracks, blank input) (Got a lot of none(s) while doing this)

And most of all — how even a small idea, if executed well, can turn into a solid portfolio project

🛠 What’s Next?
I’d love to:

Add a Streamlit UI version of this

Explore better mood detection using Transformers or OpenAI

Maybe even make a Telegram or Discord bot out of it

## 🛠 Requirements

- Python 3.8+
- `spotipy`
- `textblob`
- `colorama`

Install all dependencies:
```bash
pip install -r requirements.txt
