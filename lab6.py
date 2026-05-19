# Lab 06 - POS Tagging using NLTK
# Natural Language Processing Laboratory

import nltk

nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')

from nltk.tokenize import word_tokenize
from nltk import pos_tag

# ---------------------------------------------------------
# Step 1: Define input sentence
# ---------------------------------------------------------

sentence = "The quick brown fox jumps over the lazy dog."

# ---------------------------------------------------------
# Step 2: Tokenize sentence
# ---------------------------------------------------------

words = word_tokenize(sentence)

# ---------------------------------------------------------
# Step 3: Apply POS Tagging
# ---------------------------------------------------------

tagged_words = pos_tag(words)

# ---------------------------------------------------------
# Step 4: Display results
# ---------------------------------------------------------

print(f"\n{'Word':<20} {'POS Tag':<10}")
print("-" * 30)

for word, tag in tagged_words:
    print(f"{word:<20} {tag:<10}")