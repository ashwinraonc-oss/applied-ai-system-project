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
