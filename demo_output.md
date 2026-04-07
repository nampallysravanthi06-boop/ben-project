🚦 STARTING BACKEND DEMO 🚦

[1] Requesting a standard route from 'Central Station' to 'Airport'...

==================================================
 SCENARIO 1: NORMAL CONDITIONS 
==================================================
{
  "Heuristic Route Found": [
    "Central Station to North Park",
    "North Park to West End",
    "West End to Airport"
  ],
  "Estimated Time": "75 mins",
  "AI Recommendation": "Considering the alerts, I'd recommend taking a detour via West End instead of South Mall to avoid the major accident delay. This will add about 10 minutes to your journey, but the alternative via North Park is still crowded during rush hours, so it's better to opt for the quieter West End route. Be prepared for some extra travel time - we estimate an additional 5-7 minutes. Your total estimated time would be around 80-82 minutes.",
  "CO2 Savings": "You saved approximately 5325g of CO2 using public transport!"
}

[2] Oh no! A major accident just happened at South Mall. Injecting a real-time alert...
Alert successfully injected into the system.

[3] Requesting the identical route from 'Central Station' to 'Airport' again...

==================================================
 SCENARIO 2: DURING DISRUPTIONS 
==================================================
{
  "Heuristic Route Found (Notice it avoided South Mall!)": [
    "Central Station to North Park",
    "North Park to West End",
    "West End to Airport"
  ],
  "Estimated Time": "75 mins",
  "Active Alerts Impacting": [],
  "AI Recommendation": "\"Considering the current situation, I recommend taking the Central Station to North Park route during non-peak hours (avoiding 8am-9am) to minimize crowding. The North Park to West End leg is usually consistent at around 20 minutes. However, due to major accidents on South Mall causing severe delays, we'll need to take an alternative route that bypasses the area. This might increase your total travel time to approximately 75 minutes, as originally calculated. Would you like me to suggest a revised route or wait until the disruptions are resolved?\""
}

🎯 DEMO COMPLETE 🎯
