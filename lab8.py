# Lab 08 - Bigram Generation using NLTK
# Natural Language Processing Laboratory
import nltk
nltk.download('punkt_tab')
from nltk.tokenize import word_tokenize
from nltk import bigrams
# ---------------------------------------------------------
# Step 1: Define input text
# ---------------------------------------------------------
text = "I love natural language processing and text mining."
# ---------------------------------------------------------
# Step 2: Tokenize the text
# ---------------------------------------------------------
tokens = word_tokenize(text.lower())
print("Tokens:")
print(tokens)
# ---------------------------------------------------------
# Step 3: Generate bigrams
# ---------------------------------------------------------
bigram_list = list(bigrams(tokens))
# ---------------------------------------------------------
# Step 4: Display results
# ---------------------------------------------------------
print(f"\nTotal tokens : {len(tokens)}")
print(f"Total bigrams: {len(bigram_list)}\n")
print(f"{'#':<5} {'Bigram':<35}")
print("-" * 40)
for i, bg in enumerate(bigram_list, start=1):
   print(f"{i:<5} {str(bg):<35}")