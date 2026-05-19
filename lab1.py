import string
# Input text
text = input("Enter a text: ")
# Convert to lowercase
text = text.lower()
# Remove punctuation
clean_text = ''.join(char for char in text if char not in string.punctuation)
# Display output
print("Processed Text:", clean_text)
