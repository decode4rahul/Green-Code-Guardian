from func import *



def code_overview(code1,code2):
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
    overview_question = f"""
    COMMAND: Compare the OLD and NEW code below and describe the improvements in the exact numbered format shown in the EXAMPLE OUTPUT.  
Calculate percentages based on the methodology from the following RAG playbook from above.


    OLD CODE:
    {code1}

    NEW CODE:
    {code2}

    YOU should not do this things :
    1. DO not REVISE the CODE
    2. DO not REWRITE the correct CODE

    YOU should do this things :
    1. HIGHLIGHT THE DIFFERENCES between the OLD code and the NEW code.
    """

    query = """
    Find Differences between OLD CODE and NEW CODE
    """
    vector_index_id = "2917cdb0-0726-4bc7-8573-dd9df655b39d"
    grounding = proximity_search(query, vector_index_id)
    chat_messages.append({"role": "user", "content": f"""You are an expert code auditor.  
Use the following methodology to compare OLD and NEW code versions and produce the report exactly in the OUTPUT FORMAT from the RAG below.

{grounding}

--- OLD ---
{code1}
--- NEW ---
{code2}

REQUIREMENTS:
- Follow the OUTPUT FORMAT exactly.
- Only include categories that have improvements.
- Show percentage improvements based on the scoring rules.
- Use "Old:" and "Improved:" code snippet style.
- Keep snippets minimal but enough to illustrate the change.
- Provide a clear "Effect" and a concrete "Recommendation" for each improvement.
- In "EXECUTIVE SUMMARY" give the overall improvement % and a short highlight list.
- In "% IMPROVEMENT SUMMARY" fill in the table with calculated values.
"""})
    generated_response = model.chat(messages=chat_messages)
    overview_resp = generated_response['choices'][0]['message']['content']
    return(overview_resp)
