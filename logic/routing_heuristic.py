import networkx as nx
import json
import os

transport_network = nx.Graph()

FILES_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_graph():
    global transport_network
    transport_network = nx.Graph()
    
    js_path = os.path.join(FILES_DIR, "route_stops.json")
    if not os.path.exists(js_path):
        return
        
    with open(js_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    for route in data:
        stops = route.get('stops', [])
        if len(stops) < 2:
            continue
            
        time_per_leg = route.get('avg_journey_time_min', 30) / (len(stops) - 1)
        
        for i in range(len(stops) - 1):
            src = stops[i]['name']
            dst = stops[i+1]['name']
            
            # Use lower edge weights if multiple nodes exist so total path time adds up exactly to route time
            transport_network.add_edge(src, dst, weight=time_per_leg)

# Initialize dynamically on load
load_graph()

def get_optimized_route(source: str, destination: str, alerts: list = None):
    if source not in transport_network or destination not in transport_network:
        return None
    
    G = transport_network.copy()
    
    if alerts:
        # Dynamically penalize matching alert stations (Since we now use raw csv location strings)
        for alert in alerts:
            loc = alert.get('message', '') # Example: "Secunderabad Junction - Critical - Peak Traffic"
            for u, v in G.edges():
                if u in loc or v in loc:
                    G[u][v]['weight'] += alert.get('delay', 20)
                    
    try:
        path = nx.shortest_path(G, source=source, target=destination, weight='weight')
        total_time = nx.shortest_path_length(G, source=source, target=destination, weight='weight')
        total_dist_km = total_time * 0.5 # Rough heuristic 
        
        return {
            "path": path,
            "estimated_time_minutes": round(total_time),
            "total_distance_km": round(total_dist_km, 2),
            "routes_used": [f"{path[i]} to {path[i+1]}" for i in range(len(path)-1)]
        }
    except nx.NetworkXNoPath:
        return None
