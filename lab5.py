import nltk
nltk.download('wordnet')
nltk.download('omw-1.4')
from nltk.stem import WordNetLemmatizer
# ---------------------------------------------------------
# Step 1: Initialize the WordNetLemmatizer
# ---------------------------------------------------------
lemmatizer = WordNetLemmatizer()
# ---------------------------------------------------------
# Step 2: Define input words with their POS tags
# 'n' = noun, 'v' = verb, 'a' = adjective
# ---------------------------------------------------------
words = [
("studies", "v"),
("running", "v"),
("better", "a"),
("wolves", "n"),
("happily", "r"),
("caring", "v"),
("greatest", "a"),
("leaves", "n"),
]
# ---------------------------------------------------------
# Step 3: Apply lemmatization and display results
# ---------------------------------------------------------
print(f"{'Original Word':<20} {'POS':<10} {'Lemma':<20}")
print("-" * 50)
for word, pos in words:
      lemma = lemmatizer.lemmatize(word, pos=pos)
      print(f"{word:<20} {pos:<10} {lemma:<20}")