import nltk
nltk.download('punkt_tab')
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
# ---------------------------------------------------------
# Step 1: Define input words
# ---------------------------------------------------------
words = ["running", "studies", "jumping", "happily",
"connected", "training", "fitness", "playing"]
# ---------------------------------------------------------
# Step 2: Initialize the PorterStemmer
# ---------------------------------------------------------
stemmer = PorterStemmer()
# ---------------------------------------------------------
# Step 3: Apply stemming and display results
# ---------------------------------------------------------
print(f"{'Original Word':<20} {'Stem':<20}")
print("-" * 40)
for word in words:
   print(f"{word:<20} {stemmer.stem(word):<20}")