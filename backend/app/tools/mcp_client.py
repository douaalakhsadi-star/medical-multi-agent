import requests

def get_mcp_advice():
    response = requests.get(
        "http://127.0.0.1:9000/medical-advice"
    )

    return response.json()["advice"]