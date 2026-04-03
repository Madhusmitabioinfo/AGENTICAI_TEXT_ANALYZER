# app/sentiment_agent.py                                                                            #This function checks whether the text is positive, negative, or neutral.

                                                                                                    #It uses a simple rule-based method (checking words like love, happy, hate, sad).

def analyze_sentiment(text):                                                                        #This create a function called analyze_sentiment.Text=user input
    text_lower = text.lower()                                                                       #Convert text into lowercase.

    if "love" in text_lower or "happy" in text_lower:                                                #This code decides the sentiment of the text by checking certain words.                       
        sentiment = "positive"                                                                       #if "love" in text_lower or "happy" in text_lower:,then positive similar for hate
    elif "hate" in text_lower or "sad" in text_lower:
        sentiment = "negative"
    else:
        sentiment = "neutral"
                                                                                                  #This part returns the results of the sentiment analysis.

                                                                                                   #It sends information back to the controller.
    return {
        "sentiment": sentiment,                                                                    #This return statement sends the sentiment result along with details such as the algorithm, programming language, modules, and implementation code.
        "language": "Python",
        "algorithm": "Rule-Based Sentiment Detection",
        "modules": ["string"],
        "code": """
def analyze_sentiment(text):
    text_lower = text.lower()
    if "love" in text_lower or "happy" in text_lower:
        return "positive"
    elif "hate" in text_lower or "sad" in text_lower:
        return "negative"
    else:
        return "neutral"
"""
    }