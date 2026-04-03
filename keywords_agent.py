# app/keywords_agent.py

from collections import Counter                                                          #These modules are imported;Counter → Counts words,re → Finds words using patterns
import re

def extract_keywords(text):                                                              #Creates a function called extract_keywords

    words = re.findall(r'\b\w+\b', text.lower())                                         #This line:Converts text to lowercase,Finds all words
    common_words = Counter(words).most_common(5)                                         #Counts how many times each word appears.5 words it will show in list form

    return {
        "keywords": common_words,                                                       #This return statement sends the keyword extraction results back to the controller.
        "language": "Python",
        "algorithm": "Frequency-Based Keyword Extraction",                             #It returns information in a dictionary format.
        "modules": ["re", "collections"],
        "code": """

def extract_keywords(text):
    words = re.findall(r'\\b\\w+\\b', text.lower())
    return Counter(words).most_common(5)
"""
    }