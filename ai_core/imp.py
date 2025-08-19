import requests
import json

response = requests.get("http://127.0.0.1:5000/api/impact")
print(json.dumps(response.json(), indent=4))