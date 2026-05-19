# Lab 09 - Sentiment Analysis using NLTK VADER
# Natural Language Processing Laboratory

import nltk

nltk.download('vader_lexicon')

from nltk.sentiment import SentimentIntensityAnalyzer

# ---------------------------------------------------------
# Step 1: Initialize the SentimentIntensityAnalyzer
# ---------------------------------------------------------

sia = SentimentIntensityAnalyzer()

# ---------------------------------------------------------
# Step 2: Define input sentences
# ---------------------------------------------------------

sentences = [
    "I love this product, it is absolutely wonderful!",
    "This is the worst experience I have ever had.",
    "The weather today is okay."
]

# ---------------------------------------------------------
# Step 3: Analyze sentiment and classify each sentence
# ---------------------------------------------------------

def classify(compound):

    if compound >= 0.05:
        return "Positive"

    elif compound <= -0.05:
        return "Negative"

    else:
        return "Neutral"

# Table Header
print(f"{'Sentence':<45} {'Pos':>6} {'Neg':>6} {'Neu':>6} {'Compound':>10} {'Sentiment':<12}")

print("-" * 100)

# Sentiment Analysis
for sentence in sentences:

    scores = sia.polarity_scores(sentence)

    label = classify(scores['compound'])

    print(f"{sentence:<45} {scores['pos']:>6.2f} "
          f"{scores['neg']:>6.2f} "
          f"{scores['neu']:>6.2f} "
          f"{scores['compound']:>10.4f} "
          f"{label:<12}")