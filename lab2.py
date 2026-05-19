import nltk
nltk.download('punkt')
from nltk.tokenize import sent_tokenize, word_tokenize
# Input paragraph
text = input("Enter a paragraph: ")
# Sentence tokenization
sentences = sent_tokenize(text)
print("Sentence Tokens:")
for s in sentences:
   print(s)
# Word tokenization
print("\nWord Tokens:")
for s in sentences:
   words = word_tokenize(s)
print(words)