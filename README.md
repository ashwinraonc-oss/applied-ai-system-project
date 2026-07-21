# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

---

## How The System Works

A real music recommender works by finding similarities between songs, artists, and users. They employ a variety of recommendation algorithms including Collaborative Filtering - matching users with other users based on the songs that are shared between users, Content Based Analysis - analysing raw audio to determine energy, tempo, key, etc., and Contextual Signals - determining what songs a user plays in what context (time of day, activity).

Some prompts to answer:

- What features does each `Song` use in your system
  - The features used for each song are Genre, Mood, Energy, Acousticness, and Valence.
    Each of these features will contribute to a score that determines how close the song is to other songs that the user listens to.
- What information does your `UserProfile` store
  UserProfile should store overall preferences, such as favorite_genre, favorite_mood, target_energy, as well as a ranking of other genres and moods.
- How does your `Recommender` compute a score for each song
  Determines a categorical match (genre, mood if the song matches user's fav genre), numeric closeness (how close energy score is to user target energy), and a boolean (acoustic or not). Then these numbers are weighted weights = {genre: 3.0, mood: 1.0, energy: 1.0, acoustic: 1.0}. This is combined into 1 weighted average.

- How do you choose which songs to recommend
  Choose the top 20 songs ranked by the score outlined above.

You can include a simple diagram or bullet list if helpful.

---

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

   ```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Paste a sample of your recommender's output here as a text block so a reader can see what it produces:

```
Loaded 20 songs.

==================================================
  TOP RECOMMENDATIONS (user)
==================================================

#1  Sunrise City - Neon Echo
    Score: 4.96
    Why:
      - Genre Matches: +2.0pts
      - Mood match: +2.0pts
      - Energy matches + 0.98pts

#2  Gym Hero - Max Pulse
    Score: 3.74
    Why:
      - Genre Matches: +2.0pts
      - Energy matches + 0.87pts

#3  Rooftop Lights - Indigo Parade
    Score: 2.92
    Why:
      - Mood match: +2.0pts
      - Energy matches + 0.96pts

#4  Groove Machine - Funk Assembly
    Score: 2.00
    Why:
      - Energy matches + 1.00pts

#5  Concrete Verses - MC Grid
    Score: 1.90
    Why:
      - Energy matches + 0.95pts

==================================================
```

Loaded 20 songs.

```
==================================================
  TOP RECOMMENDATIONS (workout)
==================================================

#1  Iron Verdict - Blacksteel
    Score: 4.94
    Why:
      - Genre Matches: +2.0pts
      - Mood match: +1.0pts
      - Energy matches + 0.97pts

#2  Neon Horizon - Pulse Theory
    Score: 2.00
    Why:
      - Energy matches + 1.00pts

#3  Gym Hero - Max Pulse
    Score: 1.96
    Why:
      - Energy matches + 0.98pts

#4  Storm Runner - Voltline
    Score: 1.92
    Why:
      - Energy matches + 0.96pts

#5  Concrete Verses - MC Grid
    Score: 1.80
    Why:
      - Energy matches + 0.90pts

==================================================
```

```
Loaded 20 songs.

==================================================
  TOP RECOMMENDATIONS (study)
==================================================

#1  Focus Flow - LoRoom
    Score: 5.00
    Why:
      - Genre Matches: +2.0pts
      - Mood match: +1.0pts
      - Energy matches + 1.00pts

#2  Midnight Coding - LoRoom
    Score: 3.96
    Why:
      - Genre Matches: +2.0pts
      - Energy matches + 0.98pts

#3  Library Rain - Paper Lanterns
    Score: 3.90
    Why:
      - Genre Matches: +2.0pts
      - Energy matches + 0.95pts

#4  Twelve Bar Blues - Delta Ash
    Score: 2.00
    Why:
      - Energy matches + 1.00pts

#5  Coffee Shop Stories - Slow Stereo
    Score: 1.94
    Why:
      - Energy matches + 0.97pts

==================================================
```

```
==================================================
  TOP RECOMMENDATIONS (night drive)
==================================================

#1  Night Drive Loop - Neon Echo
    Score: 4.90
    Why:
      - Genre Matches: +2.0pts
      - Mood match: +1.0pts
      - Energy matches + 0.95pts

#2  Rooftop Lights - Indigo Parade
    Score: 1.88
    Why:
      - Energy matches + 0.94pts

#3  Island Sunlight - Roots Tide
    Score: 1.80
    Why:
      - Energy matches + 0.90pts

#4  Groove Machine - Funk Assembly
    Score: 1.80
    Why:
      - Energy matches + 0.90pts

#5  Sunrise City - Neon Echo
    Score: 1.76
    Why:
      - Energy matches + 0.88pts

==================================================
```

**Screenshot or video** _(optional)_: <!-- Insert a screenshot or demo video link here -->

---

## Experiments You Tried

Use this section to document the experiments you ran. For example:

- What happened when you changed the weight on genre from 2.0 to 0.5
- What happened when you added tempo or valence to the score
- How did your system behave for different types of users

---

## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- It only works on a tiny catalog
- It does not understand lyrics or language
- It might over favor one genre or mood

You will go deeper on this in your model card.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this

Building this recommender showed me that turning data into predictions is less mysterious than it seems: every song is just a row of features — genre, mood, energy — and the system predicts what you'll like by scoring how closely each song matches a profile of your preferences, then ranking the results. The "prediction" is really a similarity measurement plus a sort. What matters most is which features you choose to compare and how much weight you give each one, because those decisions quietly determine the entire outcome.

I also learned how easily bias and unfairness can slip into a system like this without anyone intending it. Because my model matches genre exactly and weights it most heavily, it rewards listeners with a single, mainstream taste and underserves anyone whose favorite genre has only one or two songs in the catalog. Similarly to AI, the recommender is only as accurate as the data that it is fed.
