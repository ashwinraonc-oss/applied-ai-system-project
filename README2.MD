# 🎵 Music Matcher

## Original Project

The original project was the Music Recommender Simulation. The original idea of the project was to create a list of songs and their attributes (like energy, danceability, genre, mood, etc.), then pick some subset of those songs and recommend it to a user who has a specific song preference dictionary.

## Title and Summary

My project is named Music Matcher and it is an upgrade of the original project in practically every way. Instead of relying on fake songs in a list and a user preference dictionary that needs to be created beforehand, it asks GroqAI to look up real songs from the internet to recommend it based on a user input.

## Architecture Overview

The system takes a user request, processes it through an AI path with fallbacks, and prints ranked recommendations — with humans and tests checking the results. The user types a vibe or presses Enter. A typed description sends a Groq agent (compound-mini) to search the web for real songs; a blank input falls back to ranking the local songs.csv catalog with the AI recommender, which itself falls back to the rule-based scorer if the AI is unavailable. Then, the top 5 songs are output with an explanation for each choice.

## Setup Instructions

**Prerequisites:** Python 3.10+ and Git installed.

1. **Fork and clone the repo**, then move into it:

   ```bash
   git clone https://github.com/<your-username>/applied-ai-system-final.git
   cd applied-ai-system-final
   ```

````

2. **Create and activate a virtual environment:**

   ```bash
   python -m venv .venv

   # Windows (PowerShell)
   .\.venv\Scripts\Activate.ps1
   # Mac or Linux
   source .venv/bin/activate
   ```

   (On Windows, if activation is blocked, run `Set-ExecutionPolicy -Scope Process RemoteSigned` first, or just use the full path `.\.venv\Scripts\python.exe` in place of `python` below.)

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Get a free Groq API key** (needed for the AI features — real-music web search and AI scoring):
   - Sign in at [console.groq.com](https://console.groq.com) (no credit card required).
   - Go to **API Keys → Create API Key** and copy it (it starts with `gsk_`).
   - Set it as an environment variable in the terminal you'll run from:
     ```bash
     # Windows (PowerShell)
     $env:GROQ_API_KEY = "gsk_your-key-here"
     # Mac or Linux
     export GROQ_API_KEY="gsk_your-key-here"
     ```
   - The key only lasts for the current terminal session — set it again if you open a new terminal.
   - _No key?_ The app still runs and automatically falls back to the offline rule-based recommender.

5. **Run the app:**

   ```bash
   # Windows (PowerShell)
   $env:PYTHONPATH = "src"; python src\main.py
   # Mac or Linux
   PYTHONPATH=src python src/main.py
   ```

   When prompted, type a description of what you want to hear (e.g. `upbeat indie for a road trip`) to get real songs from the web, or press Enter for a demo using the local catalog.

6. **(Optional) Run the tests:**

   ```bash
   pytest
   ```


## Sample Interactions

**Input:** `Intense Pop songs`

```

==================================================
TOP RECOMMENDATIONS
==================================================

#1 Happier Than Ever - Billie Eilish
Why: The song erupts from a whisper‑soft verse into a fierce, guitar‑driven climax that feels intensely pop‑rock.

#2 Since U Been Gone - Kelly Clarkson
Why: An anthemic pop track with soaring vocals and a punchy, high‑energy chorus that radiates intensity.

#3 Crazy In Love - Beyoncé feat. Jay‑Z
Why: A turbo‑charged pop hit driven by bold brass hits and relentless rhythm that keeps the energy soaring.

#4 Drowning - Backstreet Boys
Why: A dramatic pop ballad with powerful vocal harmonies and a soaring climax that feels emotionally intense.

#5 I Wanna Dance With Somebody (Who Loves Me) - Whitney Houston
Why: An upbeat, high‑tempo pop classic that bursts with exuberant vocals and infectious, intense energy.

==================================================

```

**Input:** `Evil songs`

```

==================================================
TOP RECOMMENDATIONS
==================================================

#1 Sympathy for the Devil - The Rolling Stones
Why: A classic rock anthem that charms listeners with its devilish storytelling.

#2 The Devil Went Down to Georgia - The Charlie Daniels Band
Why: A fiery fiddle showdown that captures the mischievous spirit of the devil.

#3 Bad Guy - Billie Eilish
Why: A modern pop hit that playfully flips the notion of being the villain.

#4 Evil - Interpol
Why: A moody indie track that drifts through dark, haunting melodies.

#5 Hells Bells - AC/DC
Why: A hard‑rock anthem that rings like a warning from the underworld.

==================================================

```

## Design Decisions

I built the project this way because the original project was interesting and useful as a learning device, but fell short when actually recommending music to the user. Instead of recommending music that doesnt exist to a user preference dictionary that is a pain to set up, I opted to create a real music recommender with a more inuitive and accessible prompting tool. Now, the user can type whatever they want and get real songs that they can listen to in real life.

## Testing Summary

The logisitics of implementing AI were more difficult than I thought. Initially, I chose Claude to use as the AI, however, there was not free version I could find that someone could reproduce without paying. Then, I chose Google Gemeni since the internet told me it was free. However, once implemented, the found that all of my API keys had a limit of 0 for some reason. Then, finally, I landed on GroqAI, which is completely free and works well enough. However, when I first implemented it, the model it was running was too large and would come back with an timout error when it looked up information on the web. Then, I switched to the GroqAI mini model, which is the one currently being used. I learned that AI can create a much more nuanced scoring system for music recommendation. In the original project, the scoring system is simple and easy to understand, but not nuanced enough for real music recommendations. With AI, there are countless criteria that is taken into account that allow for a much more accurate list of recommendations.

## Reflection

The graded responsible-AI reflection — how I collaborated with AI, one helpful and one flawed AI suggestion, and the system's limitations — is in [model_card.md](model_card.md)
```
````
