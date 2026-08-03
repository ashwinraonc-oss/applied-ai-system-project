from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass

@dataclass
class Song:
    """
    Represents a song and its attributes.
    Required by tests/test_recommender.py
    """
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float

@dataclass
class UserProfile:
    """
    Represents a user's taste preferences.
    Required by tests/test_recommender.py
    """
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool

class Recommender:
    """
    OOP implementation of the recommendation logic.
    Required by tests/test_recommender.py
    """
    def __init__(self, songs: List[Song]):
        """Stores the list of songs to recommend from."""
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        """Returns the top k songs matching the user's taste."""
        # TODO: Implement recommendation logic
        return self.songs[:k]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        """Returns a text explanation for why a song was recommended."""
        # TODO: Implement explanation logic
        return "Explanation placeholder"

def load_songs(csv_path: str) -> List[Dict]:
    """Loads songs from a CSV file into a list of dictionaries with typed values."""
    import csv

    songs: List[Dict] = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            song = {
                "id": int(row["id"]),
                "title": row["title"],
                "artist": row["artist"],
                "genre": row["genre"],
                "mood": row["mood"],
                "energy": float(row["energy"]),
                "tempo_bpm": int(row["tempo_bpm"]),
                "valence": float(row["valence"]),
                "danceability": float(row["danceability"]),
                "acousticness": float(row["acousticness"]),
            }
            songs.append(song)

    return songs

def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """Scores one song against the user's preferences and returns (score, reasons)."""
    score = 0
    reasons =[]
    energy_weight = 2
    

    distance = abs(user_prefs["target_energy"] - song["energy"])
    if song["genre"] == user_prefs["favorite_genre"]:
        score += 2
        reasons.append("Genre Matches: +2.0pts")
    if song["mood"] == user_prefs["favorite_mood"]:
        score += 1
        reasons.append("Mood match: +1.0pts")
    score += (1 - distance) * energy_weight
    energy_gap = 1 - distance
    if distance <= 0.2:
        reasons.append(f"Energy matches +{energy_gap: .2f}pts")
    elif distance > 0.2 and distance <= 0.5:
        reasons.append(f"Energy kind of matches +{energy_gap: .2f}pts")
    else:
        reasons.append(f"Energy doesn't really match +{energy_gap: .2f}pts")
    return [score, reasons]

    # TODO: Implement scoring logic using your Algorithm Recipe from Phase 2.
    # Expected return format: (score, reasons)

# Free, fast open model hosted on Groq. Swap for another Groq model id if you like.
_GROQ_MODEL = "llama-3.3-70b-versatile"

def _groq_client():
    """Builds a Groq client from the GROQ_API_KEY environment variable (lazy import)."""
    import os
    from groq import Groq

    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not set in this terminal.")
    return Groq(api_key=api_key)

def parse_taste_profile(description: str) -> Dict:
    """Uses Groq (Llama) to turn a free-text mood/vibe description into a user_prefs dict.

    e.g. "chill beats for late-night studying" ->
         {"favorite_genre": "lofi", "favorite_mood": "focused", "target_energy": 0.3}

    Returns the same {favorite_genre, favorite_mood, target_energy} shape the recommenders
    expect. Requires the `groq` package and a (free) GROQ_API_KEY environment variable.
    """
    import json

    client = _groq_client()

    prompt = (
        "Convert this free-text description of what someone wants to listen to into a "
        "music taste profile. Respond with ONLY a JSON object.\n\n"
        f'Description: "{description}"\n\n'
        "The JSON object must have exactly these keys:\n"
        '- "favorite_genre": a single lowercase genre word (e.g. lofi, pop, metal, synthwave, rock, jazz)\n'
        '- "favorite_mood": a single lowercase mood word (e.g. chill, happy, focused, aggressive, moody)\n'
        '- "target_energy": a number from 0.0 (very calm) to 1.0 (very high energy)'
    )

    resp = client.chat.completions.create(
        model=_GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},  # forces valid JSON output
    )

    data = json.loads(resp.choices[0].message.content)
    return {
        "favorite_genre": data["favorite_genre"],
        "favorite_mood": data["favorite_mood"],
        "target_energy": float(data["target_energy"]),
    }

def recommend_songs_ai(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """AI-backed recommender: Groq (Llama) scores every song semantically and explains each pick.

    Unlike score_song (which rewards exact genre/mood string matches), the model reasons
    about *fit* — genre adjacency, mood nuance, and how near each song's energy is to the
    user's target. Returns the same (song, score, explanation) shape as recommend_songs,
    so it is a drop-in replacement.

    Requires the `groq` package and a (free) GROQ_API_KEY environment variable.
    Imports are lazy so the rule-based path works without the AI dependencies installed.
    """
    import json

    client = _groq_client()

    prompt = (
        "You are a music recommender. Respond with ONLY a JSON object.\n\n"
        f"User taste profile:\n{user_prefs}\n\n"
        f"Song catalog (each song is a dict of audio features):\n{songs}\n\n"
        "Score EVERY song from 0.0 to 5.0 for how well it fits this user. Reward "
        "semantic fit rather than exact string matches: genres that feel close "
        "(e.g. lofi and chillhop) should score well together, and factor in mood and "
        "how near the song's energy is to the user's target_energy.\n\n"
        'Return a JSON object with one key "recommendations": a list of the top '
        f"{k} songs, highest score first. Each list item is an object with keys "
        '"id" (int, the song\'s id), "score" (float 0.0-5.0), and "explanation" '
        "(a warm one-sentence string explaining why it fits)."
    )

    resp = client.chat.completions.create(
        model=_GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},  # forces valid JSON output
    )

    data = json.loads(resp.choices[0].message.content)
    by_id = {song["id"]: song for song in songs}
    results: List[Tuple[Dict, float, str]] = []
    for rec in data.get("recommendations", []):
        song = by_id.get(rec.get("id"))
        if song is not None:
            results.append((song, float(rec["score"]), str(rec["explanation"])))
    return results[:k]

def _extract_json(text: str) -> Dict:
    """Parses a JSON object out of model text, tolerating surrounding prose or code fences."""
    import json

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start != -1 and end > start:
            return json.loads(text[start:end + 1])
        raise

def recommend_real_music(description: str, k: int = 5) -> List[Tuple[str, str, float, str]]:
    """Uses Groq's Compound model (built-in web search) to recommend REAL, existing songs.

    Searches the web for real tracks matching a free-text vibe and returns a list of
    (title, artist, confidence, explanation) tuples. Unlike recommend_songs_ai (which ranks
    the local songs.csv catalog of fictional songs), these are real songs discovered online.

    `confidence` (0.0-1.0) is the model's self-reported certainty that the song is real and
    fits the request — a testing signal for spotting picks a human should double-check.

    Note: Groq's Compound model does not support JSON mode, so we ask for JSON in the
    prompt and parse it defensively with _extract_json.

    Requires the `groq` package and a (free) GROQ_API_KEY environment variable.
    """
    client = _groq_client()

    prompt = (
        "Search the web and recommend REAL, existing songs that match this request:\n"
        f'"{description}"\n\n'
        f"Return the top {k} real tracks. Respond with ONLY a JSON object (no markdown, "
        "no commentary) of exactly this form:\n"
        '{"recommendations": [{"title": "...", "artist": "...", "confidence": 0.0, "explanation": "..."}]}\n'
        'Each "confidence" is a number from 0.0 to 1.0 for how certain you are that the '
        "song is real and genuinely fits the request (be honest — use lower values when "
        "you are unsure the track exists). "
        'Each "explanation" is a warm one-sentence reason the track fits. '
        "Only include songs you can verify are real."
    )

    resp = client.chat.completions.create(
        model="groq/compound-mini",  # single web-search call — far less retrieved content, avoids 413
        messages=[{"role": "user", "content": prompt}],
    )

    data = _extract_json(resp.choices[0].message.content)
    results: List[Tuple[str, str, float, str]] = []
    for rec in data.get("recommendations", []):
        title, artist = rec.get("title"), rec.get("artist")
        if not (title and artist):
            continue
        try:
            confidence = max(0.0, min(1.0, float(rec.get("confidence", 0.0))))
        except (TypeError, ValueError):
            confidence = 0.0
        results.append((str(title), str(artist), confidence, str(rec.get("explanation", ""))))
    return results[:k]

def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """Scores every song and returns the top k as (song, score, explanation) tuples."""
    songs_score = []
    for song in songs:
        score, reasons = score_song(user_prefs, song)
        explanation = ", ".join(reasons)
        songs_score.append((song, score, explanation))
    ranked = sorted(songs_score, key=lambda item: item[1], reverse=True)



    # TODO: Implement scoring and ranking logic
    # Expected return format: (song_dict, score, explanation)
    return ranked[:k]


