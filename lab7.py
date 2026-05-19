# Lab 07 - Word Frequency Distribution using NLTK FreqDist
# Natural Language Processing Laboratory
import nltk
nltk.download('punkt_tab')
nltk.download('stopwords')
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk import FreqDist
# ---------------------------------------------------------
# Step 1: Define input text
# ---------------------------------------------------------
text = ("Python is a popular language. Python is easy to learn. "
"Many people use Python for data science and machine learning.")
# ---------------------------------------------------------
# Step 2: Tokenize and lowercase
# ---------------------------------------------------------
tokens = word_tokenize(text.lower())
# ---------------------------------------------------------
# Step 3: Remove stopwords and punctuation
# ---------------------------------------------------------
stop_words = set(stopwords.words('english'))
filtered = [w for w in tokens if w.isalpha() and w not in stop_words]
# ---------------------------------------------------------
# Step 4: Build frequency distribution
# ---------------------------------------------------------
fdist = FreqDist(filtered)
# ---------------------------------------------------------
# Step 5: Display results
# ---------------------------------------------------------
print(f"Total tokens (after filtering): {len(filtered)}")
print(f"Unique words : {fdist.B()}\n")
print(f"{'Word':<20} {'Frequency':<10}")
print("-" * 30)
for word, freq in fdist.most_common(10):
   print(f"{word:<20} {freq:<10}")