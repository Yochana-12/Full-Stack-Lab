import string
def get_unique_words(sentence):
    if not sentence.strip():
        return []
    sentence = sentence.lower()
    sentence = sentence.translate(str.maketrans('', '', string.punctuation))
    words = sentence.split()
    unique_words = set(words)
    return sorted(unique_words)
sentence = input("Enter a sentence: ")
unique_words = get_unique_words(sentence)
if unique_words:
    print("Unique words in alphabetical order:")
    for word in unique_words:
        print(word)
else:
    print("No words entered. Please enter a valid sentence.")
