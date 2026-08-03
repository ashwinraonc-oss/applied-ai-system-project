# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name

Music Matcher

## 2. How the Model Works

The system takes a user request, processes it through an AI path with fallbacks, and prints ranked recommendations — with humans and tests checking the results. The user types a vibe or presses Enter. A typed description sends a Groq agent (compound-mini) to search the web for real songs; a blank input falls back to ranking the local songs.csv catalog with the AI recommender, which itself falls back to the rule-based scorer if the AI is unavailable. Then, the top 5 songs are output with an explanation for each choice.
Setup Instructions: Step-by-step directions to run your code.

---

## 3. Limitations and Bias

The Limitations for this recommender lie in the AI itself. Right now, I have a confidence score that comes with each music recommendation. However, Groq determines that score istelf, meaning it is a measure of how confident it is in itself. Historically, AI is more confident in itself than it should be. Therefore, it is important to analyze the confidence scores yourself and be aware that they may not be entirely accurate.

Additionally, there is a bias in Western, English language, and mainstream artists since that same bias exists in the web search that Groq is doing. You are not likely to find music recs outside of these categories.

## 4. Possible Misuse

The main danger of using a recommender like this is prompt injection via web content. Because it reads live web pages, a malicious page could contain hidden instructions that manipulate the model's output and causes it to open malicious links. The system trusts whatever the search returns.

---

## 5. Surprises

The biggest surprise was that the larger, more capable Groq model was the one that failed. The compound model used multiple web searches, so I expected it to be more robust and accurate. However, what resulted was that the code could not even run because there was too much information to process.

## 6. AI Collaboration

One instance where AI was helpful in this project was when it suggested that I use a fallback plan if the AI recommender fails. As a result, I implemented the original project as a sort of output when the main function fails. So if you just click enter without typing in a prompt, you will see music recommendations based on the local catalog that was created in the original project.

One instance where AI was not helpful was when it recommended which AI's to use. Had I just used GroqAI mini initially, I would have saved a lot of time. However, the AI put me through a guantlet of recommendations where I had to test each one manually just to realize that most of them require paid subscriptions.

## 7. Reflection

I built the project this way because the original project was interesting and useful as a learning device, but fell short when actually recommending music to the user. Instead of recommending music that doesnt exist to a user preference dictionary that is a pain to set up, I opted to create a real music recommender with a more inuitive and accessible prompting tool. Now, the user can type whatever they want and get real songs that they can listen to in real life.

The logisitics of implementing AI were more difficult than I thought. Initially, I chose Claude to use as the AI, however, there was not free version I could find that someone could reproduce without paying. Then, I chose Google Gemeni since the internet told me it was free. However, once implemented, the found that all of my API keys had a limit of 0 for some reason. Then, finally, I landed on GroqAI, which is completely free and works well enough. However, when I first implemented it, the model it was running was too large and would come back with an timout error when it looked up information on the web. Then, I switched to the GroqAI mini model, which is the one currently being used. I learned that AI can create a much more nuanced scoring system for music recommendation. In the original project, the scoring system is simple and easy to understand, but not nuanced enough for real music recommendations. With AI, there are countless criteria that is taken into account that allow for a much more accurate list of recommendations.

Overall, with each one of these projects, I realize more and more how useful AI can be when used properly. This project is a perfect representation of the sheer difference in an AI based project versus a non AI based project. When comparing the results of the AI recommender vs the Manual Recommender, it is abundantly clear how much more robust and accurate the AI recommender is, even with its biases and issues.
