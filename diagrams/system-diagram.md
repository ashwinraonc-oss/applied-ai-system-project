# System Diagram — Music Recommender

This diagram outlines the main components, how data flows through the system
(input → process → output), and where humans and automated tests verify the AI's results.

```mermaid
flowchart TD
    subgraph INPUT["Step 1 - Input"]
        U["User request<br/>free-text vibe, or blank"]
    end

    subgraph PROCESS["Step 2 - Processing: AI with fallbacks"]
        direction TB
        DEC{"Typed a<br/>description?"}
        WEB["AGENT + RETRIEVER<br/>Groq compound-mini<br/>searches the WEB for real songs"]
        CSV["RETRIEVER<br/>load_songs reads data/songs.csv"]
        AISCORE["AI RECOMMENDER<br/>recommend_songs_ai<br/>Groq Llama scores the catalog"]
        RULE["RULE-BASED SCORER<br/>score_song<br/>genre/mood match + energy distance"]
    end

    subgraph OUTPUT["Step 3 - Output"]
        OUT["Top 5 recommendations<br/>+ explanations<br/>printed to terminal"]
    end

    subgraph CHECK["Verification: humans + automated tests"]
        HUMAN["HUMAN REVIEW<br/>Are the songs real?<br/>Do the explanations make sense?"]
        TEST["EVALUATOR / TESTER<br/>pytest - test_recommender.py<br/>checks ranking + non-empty explanation"]
    end

    U --> DEC
    DEC -->|Yes| WEB
    DEC -->|No| CSV
    WEB -->|"on error: 413 / no key"| CSV
    CSV --> AISCORE
    AISCORE -->|"on error / no key"| RULE
    WEB --> OUT
    AISCORE --> OUT
    RULE --> OUT
    OUT --> HUMAN
    HUMAN -->|"looks off -> refine request"| U
    TEST -.verifies.-> AISCORE
    TEST -.verifies.-> RULE
```

## Components

- **Retriever** — `load_songs` (reads the local `data/songs.csv` catalog) and the web search inside the Groq Compound model (retrieves real songs from the internet).
- **Agent** — `groq/compound-mini`, which autonomously decides to run a web search and gather results before answering.
- **AI recommender** — `recommend_songs_ai`, where a Groq Llama model scores the local catalog by semantic fit.
- **Rule-based scorer** — `score_song`, the deterministic baseline (exact genre/mood match + energy distance).
- **Evaluator / Tester** — `pytest` (`tests/test_recommender.py`) plus human review of the AI's picks and explanations.

## Data flow

1. **Input** — the user describes what they want to hear, or presses Enter.
2. **Processing** — a typed description triggers a real-web song search; otherwise (or on error) the system ranks the local catalog with the AI recommender, falling back to the rule-based scorer if the AI is unavailable.
3. **Output** — the top 5 recommendations, each with an explanation, printed to the terminal.

## Where AI results are checked

- **Human review** — the person confirms the songs are real and the explanations are sensible (a check against hallucination), and can refine the request and try again.
- **Automated tests** — `pytest` verifies the recommenders rank correctly and always return a non-empty explanation.
- **Fallback safety net** — the `on error` arrows show the layered fallbacks (web → local catalog → rule-based) that keep the app producing output even when the AI path fails.
