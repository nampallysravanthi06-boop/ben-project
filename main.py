from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
import random
import json
import os

# Core module imports
from logic.routing_heuristic import get_optimized_route, transport_network
from ai.llm_engine import generate_recommendation
from logic.realtime_alerts import get_active_alerts
from logic.sustainability import calculate_co2_savings
from database.chroma_store import query_chroma
from data_mock import populate_mock_data

FILES_DIR = os.path.dirname(os.path.abspath(__file__))

app = FastAPI(title="TransitAI Backend", description="CPU-Optimized RAG Backend")

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---- Request Models ----
class QueryRequest(BaseModel):
    question: str

class OptimizeRequest(BaseModel):
    source: str
    destination: str

# ---- Mock State ----
total_passengers_today = 14500
base_co2_saved = 12500 # kg

# ---- REST Endpoints ----

@app.get("/")
def read_root():
    return FileResponse("index.html")


@app.post("/api/query")
def api_query(req: QueryRequest):
    # Retrieve semantic context
    kb_context = query_chroma(req.question)
    
    # Send generic recommendation prompt
    # Re-using the generate_recommendation logic with generic routing to satisfy AI Chat
    # For a general question devoid of strict routes, we just say 'None'
    response_text = generate_recommendation(
        source="Any", 
        destination="Any",
        heuristic_route={"info": req.question},
        alerts=get_active_alerts(),
        rag_context=kb_context,
        is_general_query=True
    )
    return {
        "answer": response_text,
        "sources": kb_context
    }

@app.get("/api/alerts")
def api_alerts():
    # Wrap in standard format
    return {
        "alerts": get_active_alerts()
    }

@app.get("/api/sustainability")
def api_sustainability():
    # Return aggregated data
    return {
        "co2_saved_kg": base_co2_saved,
        "fuel_saved_liters": int(base_co2_saved * 0.43), # approximation
        "buses_optimized": 15
    }

@app.post("/api/optimize")
def api_optimize(req: OptimizeRequest):
    alerts = get_active_alerts()
    heuristic_route = get_optimized_route(req.source, req.destination, alerts=alerts)
    if not heuristic_route:
        raise HTTPException(status_code=404, detail="No route found.")
    
    savings = calculate_co2_savings(heuristic_route.get("total_distance_km", 0))
    # Update global metric for fun UI updates
    global base_co2_saved
    base_co2_saved += savings.get("co2_saved_g", 0) / 1000.0

    return {
        "route_plan": heuristic_route,
        "alerts_avoided": len([a for a in alerts if any(r in heuristic_route.get("routes_used", []) for r in a.get("affected_routes", []))]),
        "co2_details": savings
    }

@app.post("/api/ingest")
def api_ingest():
    try:
        populate_mock_data()
        return {"status": "success", "docs_loaded": 5}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.get("/api/routes")
def api_routes():
    """Endpoint to return available stations and geometry map"""
    js_path = os.path.join(FILES_DIR, "route_stops.json")
    stations = {}
    edges = []
    
    if os.path.exists(js_path):
        with open(js_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            colors = ['red', 'blue', 'green', 'yellow', 'purple', 'cyan', 'pink']
            for c_idx, route in enumerate(data):
                color = colors[c_idx % len(colors)]
                stops = route.get('stops', [])
                for i in range(len(stops)):
                    stations[stops[i]['name']] = [stops[i]['lat'], stops[i]['lng']]
                    if i < len(stops) - 1:
                        edges.append([stops[i]['name'], stops[i+1]['name'], color])
                        
    return {
        "stations": sorted(list(stations.keys())),
        "geometry": {
            "coords": stations,
            "edges": edges
        }
    }

@app.get("/api/dashboard")
def api_dashboard():
    # Dynamically calculate from demand_data.json
    js_path = os.path.join(FILES_DIR, "demand_data.json")
    
    total_passengers = 0
    busiest = {}
    hours_demand = [0]*24
    
    if os.path.exists(js_path):
        with open(js_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            for row in data:
                d = row.get("avg_demand", 0)
                total_passengers += d
                busiest[row["route_name"]] = busiest.get(row["route_name"], 0) + d
                if 0 <= row["hour"] <= 23:
                    hours_demand[row["hour"]] += d

    busiest_sorted = sorted([{"name": k, "count": v} for k, v in busiest.items()], key=lambda x: x["count"], reverse=True)

    return {
        "total_routes": len(list(transport_network.edges)),
        "total_passengers_today": total_passengers,
        "peak_hours": f"{hours_demand.index(max(hours_demand))}:00" if hours_demand else "N/A",
        "co2_saved": int(total_passengers * 0.94),
        "hourly_demand": hours_demand[6:22],
        "top_routes": busiest_sorted[:5]
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
