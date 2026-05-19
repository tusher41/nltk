import nltk
nltk.download('punkt_tab')
nltk.download('stopwords')
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

text = ("Natural Language Processing is a fascinating field of "
"Artificial Intelligence. It helps computers understand "
"and interpret human language in a meaningful way.")
# ---------------------------------------------------------
# Step 2: Tokenize the text into words
# ---------------------------------------------------------
tokens = word_tokenize(text)
print("Original Tokens:")
print(tokens)
print(f"Total token count : {len(tokens)}")
# ---------------------------------------------------------
# Step 3: Load the English stopword list
# ---------------------------------------------------------
stop_words = set(stopwords.words('english'))
# ---------------------------------------------------------
# Step 4: Remove stopwords using list comprehension
# ---------------------------------------------------------
filtered_tokens = [word for word in tokens
if word.lower() not in stop_words]
print("\nFiltered Tokens (Stopwords Removed):")
print(filtered_tokens)
print(f"Filtered token count : {len(filtered_tokens)}")
# ---------------------------------------------------------
# Step 5: Display removed stopwords
# ---------------------------------------------------------
removed = [word for word in tokens
if word.lower() in stop_words]
print("\nRemoved Stopwords:")
print(removed)
# ---------------------------------------------------------
# Step 6: Compute and display Reduction Ratio
# ---------------------------------------------------------
ratio = (len(removed) / len(tokens)) * 100
print(f"\nReduction Ratio : {ratio:.2f}%")