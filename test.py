import requests

url = "http://localhost:8000/plan_route"
payload = {
    "source": "Central Station",
    "destination": "Airport",
    "preferences": "Eco-friendly"
}

try:
    response = requests.post(url, json=payload)
    print("STATUS:", response.status_code)
    print("RESPONSE:", response.json())
except Exception as e:
    print("ERROR:", str(e))
