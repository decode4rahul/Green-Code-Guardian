from func import *
import re
import re

import re

def parse_plaintext_report(text: str):
    text = text.replace('\r\n', '\n').replace('\r', '\n').strip()
    issues = []

    # Match sections like: "1. **CATEGORY** ..." until next heading
    block_re = re.compile(
        r'(?m)^\s*(?:\d+\.\s*)?\*\*(.+?)\*\*\s*(.*?)\s*(?=^\s*(?:\d+\.\s*)?\*\*.+?\*\*|\Z)',
        re.DOTALL
    )

    for m in block_re.finditer(text):
        category = m.group(1).strip()   # keep the category exactly as written
        block = m.group(2).strip()

        # LEVEL
        m_level = re.search(r'(?im)^\s*LEVEL:\s*([^\n]+)', block)
        level = m_level.group(1).strip() if m_level else "UNKNOWN"

        # FIX
        m_fix = re.search(r'(?is)\bFIX:\s*(.*?)(?=\n\s*CODE:|\Z)', block)
        fix = m_fix.group(1).strip() if m_fix else ""

        # CODE (prefer fenced block after CODE:)
        code = ""
        m_code_fenced = re.search(r'(?is)\bCODE:\s*```(?:\w+)?\n(.*?)```', block)
        if m_code_fenced:
            code = m_code_fenced.group(1).strip()
        else:
            m_code_plain = re.search(r'(?is)\bCODE:\s*(.*)\Z', block)
            if m_code_plain:
                code = m_code_plain.group(1).strip()

        issues.append({
            "type": category,  # raw category as is
            "level": level,
            "fix": fix,
            "code": code
        })

    return issues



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
    with open('ai_core/temp/analyzed_resp.txt', 'w') as file:
        file.write(analysed_resp)
    val =  parse_plaintext_report(analysed_resp)
    # print("ANALYZED RESP : ", analysed_resp)
    # print("ANALYZED FORMATR : ", val)
    return val



