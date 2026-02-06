# A simple frequency counter for alphabetic characters in a string.
# This script counts how often each letter appears in the input text.
# It ignores case and non-alphabetic characters.
from collections import defaultdict


def get_frequency(text): 
    """Counts the frequency of each alphabetic character in a string."""
    # Using defaultdict to simplify counting
    # Creates a dictionary called frequency where each key will be a letter.
    frequency = defaultdict(int) # Default to 0 for any new letter
    for char in text.lower(): # Convert to lowercase to ensure case insensitivity
        if 'a' <= char <= 'z': # Check if the character is an alphabet letter
            frequency[char] += 1 # Increment the count for this letter
    return frequency # Return the frequency dictionary with letter counts.
# Example usage
sample_text = "This is a sample text for frequency analysis."
freq = get_frequency(sample_text)
print("Letter frequencies:", freq)