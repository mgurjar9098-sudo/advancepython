# 24) Write a Python program to match a word in a string using re.match()

import re

# Input string
text = "Python is a powerful programming language"

# Word to match
word = input("Enter word to match: ")

# Using re.match()
result = re.match(word, text)

if result:
    print("Word matched at the beginning of the string!")
    print("Matched word:", result.group())
else:
    print("No match found at the beginning of the string!")