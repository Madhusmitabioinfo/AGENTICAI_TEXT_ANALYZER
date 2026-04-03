# app/stats_agent.py

import re                                                                                 #Used to find patterns in text. Here it helps to separate sentences

def compute_stats(text):                                                                   #It takes text as input.It will calculate statistics about the text.

    words = text.split()                                                                   #This line splits the text into words.
    sentences = re.split(r'[.!?]+', text)                                                  #This splits text into sentences.Separates text using .!?.This removes empty sentences.
    sentences = [s for s in sentences if s.strip()]

    word_count = len(words)                                                                #Counts total words.
    sentence_count = len(sentences)                                                        #Counts total sentences.
    char_count = len(text)                                                                 #Counts total characters.

    avg_word_length = (                                                                   #This calculates average word length.
        round(sum(len(word) for word in words) / word_count, 2)
        if word_count > 0 else 0                                                          #This prevents error.
    )

    return {                                                                              # This return statement sends all the results of the stats analysis back to the controller.It returns a dictionary with:
        "word_count": word_count,
        "sentence_count": sentence_count,                                                 #The main calculated statistics;Extra info about the code, algorithm, language, and modules
        "char_count": char_count,
        "avg_word_length": avg_word_length,
        "language": "Python",
        "algorithm": "Regex-Based Statistical Text Analysis",
        "modules": ["re"],
        "code": """

def compute_stats(text):                                                                   #This stores the function code as a string:1.It is not executed2.Used for explanation or display in your agentic AI system
    words = text.split()
    sentences = re.split(r'[.!?]+', text)                                                  #This part is useful because controller gets results;UI or logs show algorithm and code for explanation
    return {
        "word_count": len(words),
        "sentence_count": len(sentences),
        "char_count": len(text)
    }
"""
    }