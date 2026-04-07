import csv
import os

FILES_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def get_active_alerts():
    """Reads real-time CSV data to simulate active alerts."""
    csv_path = os.path.join(FILES_DIR, "traffic_congestion.csv")
    alerts = []
    
    if not os.path.exists(csv_path):
        return alerts
        
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # We filter for only High or Critical congestions representing active problems
            if row['congestion_level'] in ['High', 'Critical']:
                alerts.append({
                    "id": f"alert-{row['route_id']}-{row['location']}",
                    "message": f"{row['location']} - {row['congestion_level']} - {row['incident_type']}",
                    "delay": int(row['delay_caused_minutes']),
                    "severity": row['congestion_level'].lower()
                })
                
    # Return a unique top 10 most critical alerts based on max delay instead of 100 entries so Dashboard doesn't clutter
    alerts.sort(key=lambda x: x['delay'], reverse=True)
    return alerts[:10]
