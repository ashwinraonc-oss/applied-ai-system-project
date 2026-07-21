"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from recommender import load_songs, recommend_songs


def main() -> None:
    songs = load_songs("data/songs.csv") 
    print(f"Loaded {len(songs)} songs.")

    # Starter example profile
    user_prefs = {"favorite_genre": "pop", "favorite_mood": "happy", "target_energy": 0.8}

    # Study session: calm, low-energy lofi
    study_prefs = {"favorite_genre": "lofi", "favorite_mood": "focused", "target_energy": 0.4}

    # Workout: high-energy, aggressive metal
    workout_prefs = {"favorite_genre": "metal", "favorite_mood": "aggressive", "target_energy": 0.95}

    # Late-night drive: moody, mid-energy synthwave
    night_drive_prefs = {"favorite_genre": "synthwave", "favorite_mood": "moody", "target_energy": 0.7}

    # Swap this variable to try a different profile:
    # user_prefs / study_prefs / workout_prefs / night_drive_prefs

    recommendations = recommend_songs(night_drive_prefs, songs, k=5)

    print("\n" + "=" * 50)
    print("  TOP RECOMMENDATIONS")
    print("=" * 50)

    for rank, rec in enumerate(recommendations, start=1):
        # You decide the structure of each returned item.
        # A common pattern is: (song, score, explanation)
        song, score, explanation = rec

        print(f"\n#{rank}  {song['title']} - {song['artist']}")
        print(f"    Score: {score:.2f}")
        print("    Why:")
        for reason in explanation.split(", "):
            print(f"      - {reason}")

    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
