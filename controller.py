# app/controller.py

import sentiment_agent                                                        #This import the three AI agents sentiment agent that analyzes sentiment
import keywords_agent
import stats_agent                                                            #keyword agent that extarcts keywords and stats agent that compute statistics


def decide_algorithm(text, task_choice):                                     #This is a function which will decide which agents to run
    if task_choice == "Sentiment":                                            #Text means user input,task_choice means selected task from UI
        return ["sentiment"]
    elif task_choice == "Keywords":
        return ["keywords"]
    elif task_choice == "Stats":
        return ["stats"]
    else:
        return ["sentiment", "keywords", "stats"]                         # If you dont want to run a particular agent,you can run all


def controller(text, agent_list):

    result = {}                                                          #Stores final simple results
    explanation = {}                                                     #Stores detailed output from agents      
                                                                                    
    if "sentiment" in agent_list:                                       #Check whether sentiment analysis is required.If yes,then run sentiment agent
        output = sentiment_agent.analyze_sentiment(text)                #Send text to sentiment agent.
        result["sentiment"] = output["sentiment"]                       #Store only main result.
        explanation["Sentiment Agent"] = output                         #Store full details.

    if "keywords" in agent_list:                                       #Check weather keyword extraction is required.If yes,run keyword agent
        output = keywords_agent.extract_keywords(text)                 #Send text to Keyword agent
        result["keywords"] = output["keywords"]                        #Store only main results #Take keywords from the agent and save them as final result.
        explanation["Keywords Agent"] = output                         #This line stores the full details from the Keywords Agent into the explanation box.

    if "stats" in agent_list:                                          #Check stats is required.If yes,run stats agent
        output = stats_agent.compute_stats(text)                       #Send text to stats agent.
        result["stats"] = {                                            #Stats calculate word count,sentence count,character count and avg word length
            "word_count": output["word_count"],                        #User text → Stats Agent → Calculate numbers → Save results
            "sentence_count": output["sentence_count"],                #This code checks if statistics are needed, sends the text to the stats agent, and stores the results.
            "char_count": output["char_count"],
            "avg_word_length": output["avg_word_length"]
        }
        explanation["Stats Agent"] = output

    return {
        "analysis": result,                                             #This part sends the final output back to the program.Analysis:Simple result;Explanation:Detailed results
        "explanation": explanation
    }