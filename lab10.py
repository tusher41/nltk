import nltk
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')
nltk.download('maxent_ne_chunker_tab')
nltk.download('words')
from nltk.tokenize import word_tokenize
from nltk import pos_tag, ne_chunk
# ---------------------------------------------------------
# Step 1: Define input sentence
# ---------------------------------------------------------
sentence = "Barack Obama was born in Hawaii and later studied at HarvardUniversity."
# ---------------------------------------------------------
# Step 2: Tokenize the sentence
# ---------------------------------------------------------
tokens = word_tokenize(sentence)
# ---------------------------------------------------------
# Step 3: Apply POS tagging
# ---------------------------------------------------------
tagged = pos_tag(tokens)
print("POS Tagged:")
print(tagged)
# ---------------------------------------------------------
# Step 4: Apply NER chunking
# ---------------------------------------------------------
chunked = ne_chunk(tagged, binary=False)
# ---------------------------------------------------------
# Step 5: Display the chunk tree
# ---------------------------------------------------------
print("\nChunk Tree:")
print(chunked)
# ---------------------------------------------------------
# Step 6: Extract and display named entities only
# ---------------------------------------------------------
print(f"\n{'Named Entity':<30} {'Label':<20}")
print("-" * 50)
for subtree in chunked:
 if hasattr(subtree, 'label'):
  entity = " ".join(word for word, tag in subtree.leaves())
  label = subtree.label()
  print(f"{entity:<30} {label:<20}") 