from func import *



def imapct_overview(code1,code2):
    parameters = {
    "frequency_penalty": 0,
    "max_tokens": 1000,
    "presence_penalty": 0,
    "temperature": 0,
    "top_p": 1
    }

    model_id = "ibm/granite-3-3-8b-instruct"
    model = ModelInference(
        model_id = model_id,
        params = parameters,
        credentials = credentials,
        project_id = project_id,
        # space_id = space_id
    )
    chat_messages = []
    query = """
    RAG rules for numeric energy comparison ONLY: use electricity_watts_old/new and cpu_watts_old/new; compute % savings; strict template output; no assumptions.
    """
    vector_index_id = "3789df89-2266-413c-bbc3-9ac4c0fe6351"
    grounding = proximity_search(query, vector_index_id)
    chat_messages.append({"role": "user", "content": f"""You are a expert in analysing Codes and determine their average power supply and metics hypothetically. Use the Data Below to answer the PROMPT
                          
{grounding}


PROMPT:

OLD CODE
--------
{code1}

NEW CODE
--------
{code2}

YOU should not do this things :
    1. DO not REVISE the CODE 
    2. DO not REWRITE the CODE
    

YOU should do this things :
    2. Follow the OUTPUT FORMAT correctly.
"""})
    generated_response = model.chat(messages=chat_messages)
    impact_resp = generated_response['choices'][0]['message']['content']
    return(impact_resp)
