import requests

try:
    print("TESTING /api/dashboard")
    res = requests.get("http://localhost:8000/api/dashboard")
    print("STATUS:", res.status_code)
    print("RESPONSE:", res.text)
    
    print("\nTESTING /api/alerts")
    res = requests.get("http://localhost:8000/api/alerts")
    print("STATUS:", res.status_code)
    print("RESPONSE:", res.text)
except Exception as e:
    print("Error:", str(e))
