from func import *



def sanitize_code(analysis_resp,code):
    chat_messages = []
    sanitize_question = f"""
    COMMAND: Revise this Code , Fix The problems Mentioned below

    PROBLEMS:
    {analysis_resp}

    CODE TO BE FIXED:
    {code}


    OUTPUT FORMAT:
    FINAL CODE : <code goes here>

    Output Example:

    FINAL CODE : <code goes here>


    YOU should do this things :
    1. Use the GIVEN PROBELMS , to FIX the CODE
    2. Check Input Validations , try-except Blocks , security issues
    """

    query = """
    Fix SECURITY problems , SYNTAX issues, CODE errors
    """
    vector_index_id = "e6e88f1e-e189-4add-887d-838b91bacff0"
    grounding = proximity_search(query, vector_index_id)
    chat_messages.append({"role": "user", "content": f"""Use this DATASET to answer the PROMPT

    {grounding}

    PROMPT: {sanitize_question}"""})
    generated_response = model.chat(messages=chat_messages)
    sanitize_resp = generated_response['choices'][0]['message']['content']
    return(extract_code_block(sanitize_resp))


