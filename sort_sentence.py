# Function to sort the words in a sentence alphabetically
def sort_sentence(sentence):
    # Split the sentence into a list of words
    words = sentence.split()
    
    # Sort the words in ascending (alphabetical) order
    words.sort()
    
    # Return the sorted list of words
    return words

# Convert the sentence to lowercase to ensure consistent sorting
sentence = "I can do it".lower()

# Call the function and print the sorted words
print(sort_sentence(sentence))