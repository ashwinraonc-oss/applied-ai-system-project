# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name

Give your model a short, descriptive name.  
Sound Ghost

---

## 2. Intended Use

Describe what your recommender is designed to do and who it is for.

Prompts:

- What kind of recommendations does it generate
  The user describes their taste as a small profile — a favorite genre, a favorite mood, and a target energy level (from calm to intense). Sound Ghost compares every song in the catalog against that profile, gives each song a match score, and presents the top few as its recommendations
- What assumptions does it make about the user
  It assumes that the user preferences dictionary creates an accurate picture of what a listener is looking for.
- Is this for real users or classroom exploration
  Its purpose is to demonstrate and reason about how a recommendation engine scores and ranks items — and where such systems can develop biases — rather than to serve listeners at scale

---

## 3. How the Model Works

Explain your scoring approach in simple language.

Prompts:

- What features of each song are used (genre, energy, mood, etc.)
  Genre, Mood, and energy
- What user preferences are considered
  A user's favorite genre, their favorite mood, and a target energy level they're in the mood for
- How does the model turn those into a score
  For each Genre and Mood match, a specific number of points is awarded. Then the closer the energy is between the user's preference and the song, the more points are awarded. All of these points are added up.
- What changes did you make from the starter logic
  The starter version didn't actually recommend anything. it just handed back the first few songs in the catalog, in whatever order they happened to appear. I replaced that with a real scoring system

Avoid code here. Pretend you are explaining the idea to a friend who does not program.

---

## 4. Data

Describe the dataset the model uses.

Prompts:

- How many songs are in the catalog
  20
- What genres or moods are represented
  pop, indie pop, lofi, rock, metal, ambient, jazz, blues, classical, synthwave, EDM, hip hop, reggae, country, funk, R&B, and folk
- Did you add or remove data
  I added 10 songs to the list to represent a wider breadth of genres.
- Are there parts of musical taste missing in the dataset
  Yes, subgenres are missing. Additionally, there are only 17 genres and 20 songs meaning each genre gtes about 1 song.

---

## 5. Strengths

Where does your system seem to work well

Prompts:

- User types for which it gives reasonable results
  The recommender works best for listeners with a clear, mainstream genre preference that the catalog actually covers
- Any patterns you think your scoring captures correctly
  The model reliably rewards songs that hit multiple criteria at once. A song that matches the listener's genre and sits close to their target energy will always stand out.
- Cases where the recommendations matched your intuition
  For the pop / happy / high-energy profile, Sunrise City came out on top as a bright, upbeat, high-energy pop track.

For the workout profile (metal / aggressive / 0.95), the top pick was Iron Verdict by Blacksteel, which matched all three criteria

---

## 6. Limitations and Bias

Where the system struggles or behaves unfairly.

Prompts:

- Features it does not consider
  My recommender does not consider any subgenres, such as Indie Pop or Synthwave Pop. These genres would be considered completely different genres than Pop when, in reality, they are similar. The scoring system would not reflect that.
- Genres or moods that are underrepresented
  There are plenty of genres that are not inlcuded in the Songs list. No subgenres are inlcuded as well, making the recommender only accurate for broad strokes.
- Cases where the system overfits to one preference
  Genre is weighted heavier than all other criteria. If a user likes a genre but feels more attached to the mood of a song, the recommender would not reflect that.
- Ways the scoring might unintentionally favor some users
  The Genre scoring system would benefit users who have a more uniform music preference. If they only like pop songs, the recommender will be more accurate than if they liked Pop, Reggae, Rock, etc.

---

## 7. Evaluation

How you checked whether the recommender behaved as expected.

Prompts:

- Which user profiles you tested
  I tested the Night Drive Prefs
- What you looked for in the recommendations
  I looked for the score that each song had as well as what the difference between the scores of each song were for a given user preference.
- What surprised you
  I was surprised that removing all points for Mood matches did not change the ranking much at all.
- Any simple tests or comparisons you ran
  I removed all points awarded for a Mood match, and I found that there was little to no change in the song rankings or recommendations. I suspect this is because the top 5 songs recommended have multiple criteria that fit the user preferences, so the ones at the top stand out among the entire list. Removing any one of those criteria will not drastically change the rankings.

No need for numeric metrics unless you created some.

---

## 8. Future Work

Ideas for how you would improve the model next.

Prompts:

- Additional features or preferences
  bring in the attributes already sitting unused in the catalog — acousticness, danceability, tempo, and valence — so a listener could ask for, say, "acoustic and mellow" or "danceable" and have that actually shape the results
- Better ways to explain recommendations
  Phrasing them as sentences ("Recommended because it's an upbeat pop track with the high energy you wanted") instead of short blurbs.
- Improving diversity among the top results
  Because the list is ranked purely by score, a user can get five very similar songs and never see anything outside their stated genre. There could be a slot that gives a recommendation from another genre.
- Handling more complex user tastes
  Let users express multiple favorites and add a genre-similarity map so related styles like pop and indie pop award partial credit instead of nothing

---

## 9. Personal Reflection

A few sentences about your experience.

Prompts:

- What you learned about recommender systems
  I learned the specific ways that a music recommender like spotify decides which songs to recommend to users.
- Something unexpected or interesting you discovered
  The most surprising thing was that when I turned off the points for mood matches, the recommendations barely changed. I expected removing a whole criterion to shake up the list, but the top songs stayed on top
- How this changed the way you think about music recommendation apps
  It made me realize that the apps I use are constantly making invisible decisions about what to show me, and that those decisions feed me more of what I already like and rarely anything new
