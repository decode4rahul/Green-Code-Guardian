import os
from ibm_watsonx_ai import APIClient, Credentials
from ibm_watsonx_ai.foundation_models import ModelInference
from ibm_watsonx_ai.foundation_models.utils import Toolkit
from dotenv import load_dotenv
import re


load_dotenv()  
def proximity_search( query , vector_index_id ):

    api_client = APIClient(
        project_id=project_id,
        credentials=credentials,
    )

    document_search_tool = Toolkit(
        api_client=api_client
    ).get_tool("RAGQuery")

    config = {
        "vectorIndexId": vector_index_id,
        "projectId": project_id
    }

    results = document_search_tool.run(
        input=query,
        config=config
    )

    return results.get("output")


api_key = os.getenv("IBM_CLOUD_API_KEY")
project_id = os.getenv("WATSONX_PROJECT_ID")
watsonx_url = os.getenv("WATSONX_URL")

if not api_key or not project_id or not watsonx_url:
    raise ValueError("Missing API Key, Project ID, or URL. Check your .env file.")

credentials = Credentials(
    url="https://us-south.ml.cloud.ibm.com",
    api_key=api_key
)


parameters = {
    "frequency_penalty": 0,
    "max_tokens": 2000,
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


def extract_code_block(text: str) -> str:
    code_block_match = re.search(r"```(?:python)?\s*(.*?)```", text, re.DOTALL)
    
    if code_block_match:
        code = code_block_match.group(1)
    else:
        code = text
    
    return code

