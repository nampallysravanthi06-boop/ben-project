import requests
import json
import time

BASE_URL = "http://localhost:8000"

def write_section(f, title, data):
    f.write(f"\n{'='*50}\n")
    f.write(f" {title} \n")
    f.write(f"{'='*50}\n")
    if isinstance(data, dict):
        f.write(json.dumps(data, indent=2) + "\n")
    else:
        f.write(str(data) + "\n")

with open("demo_output.md", "w", encoding="utf-8") as f:
    f.write("🚦 STARTING BACKEND DEMO 🚦\n")

    # 1. Standard Route Request
    f.write("\n[1] Requesting a standard route from 'Central Station' to 'Airport'...\n")
    payload = {
        "source": "Central Station",
        "destination": "Airport",
        "preferences": "fastest route"
    }
    response1 = requests.post(f"{BASE_URL}/plan_route", json=payload)
    data1 = response1.json()

    write_section(f, "SCENARIO 1: NORMAL CONDITIONS", {
        "Heuristic Route Found": data1.get("recommended_route", {}).get("routes_used", []),
        "Estimated Time": f"{data1.get('recommended_route', {}).get('estimated_time_minutes', 0)} mins",
        "AI Recommendation": data1.get("ai_recommendation"),
        "CO2 Savings": data1.get("sustainability", {}).get("message")
    })

    # 2. Inject an Alert
    f.write("\n[2] Oh no! A major accident just happened at South Mall. Injecting a real-time alert...\n")
    alert_payload = {
        "message": "Major accident at South Mall causing severe delays.",
        "affected_routes": ["Central Station to South Mall", "South Mall to Airport"]
    }
    requests.post(f"{BASE_URL}/simulate_alert", json=alert_payload)
    f.write("Alert successfully injected into the system.\n")

    # 3. Requesting the route again to see dynamic changes
    time.sleep(2)
    f.write("\n[3] Requesting the identical route from 'Central Station' to 'Airport' again...\n")
    response2 = requests.post(f"{BASE_URL}/plan_route", json=payload)
    data2 = response2.json()

    write_section(f, "SCENARIO 2: DURING DISRUPTIONS", {
        "Heuristic Route Found (Notice it avoided South Mall!)": data2.get("recommended_route", {}).get("routes_used", []),
        "Estimated Time": f"{data2.get('recommended_route', {}).get('estimated_time_minutes', 0)} mins",
        "Active Alerts Impacting": data2.get("active_alerts_affecting_route", []),
        "AI Recommendation": data2.get("ai_recommendation")
    })

    f.write("\n🎯 DEMO COMPLETE 🎯\n")
