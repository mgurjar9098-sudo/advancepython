# : 23) Write a Python program to search for a word in a string using 
# re.search()

import re

# Input string
text = "Python is a powerful programming language"

# Word to search
word = input("Enter word to search: ")

# Search using re.search()
result = re.search(word, text)

if result:
    print("Word found in the string!")
  
else:
    print("Word not found in the string!")