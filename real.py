from func import *


def analyze_code(code):
    chat_messages = []
    analysis_question = f"""
    COMMAND: Analyse The code to find Security Issues, Syntax Errors , Data Misuses

    CODE TO BE ANALYZED:
    {code}


    OUTPUT FORMAT:
    1. EACH ISSUES MARKED BY BULLET POINTS using **
    2. Mark Each Issues with a LEVEL: CRITICAL , WARNING , SUGGESTION

    Output Example:

    1. **SYNTAX ERROR**
        LEVEL : CRITICAL
        FIX :  explanaation of the problem
        CODE : <code goes here>

    2. **SECURITY ISSUE**
        LEVEL : WARNING
        FIX :  explanaation of the problem
        CODE :  <code goes here>


    YOU should not do this things :
    1. DO not REVISE the CODE 
    2. DO not REWRITE the correct CODE

    YOU should do this things :
    1. Pure ANALYSIS of the code wherever there is a Problem
    2. 500 WORD LIMIT , try to FINISH within 500 words
    """

    query = """
    Find SECURITY problems , SYNTAX issues, CODE errors
    """
    vector_index_id = "a88903c7-e1e5-44f0-b823-a424d2ee91b3"
    grounding = proximity_search(query, vector_index_id)
    chat_messages.append({"role": "user", "content": f"""Use this DATASET to answer the PROMPT

    {grounding}

    PROMPT: {analysis_question}"""})
    generated_response = model.chat(messages=chat_messages)
    analysed_resp = generated_response['choices'][0]['message']['content']
    return analysed_resp


