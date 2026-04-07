def calculate_co2_savings(distance_km: float):
    """
    Calculates estimated CO2 savings comparing this public transport trip against
    a typical single-occupant gasoline car.
    
    Stats: 
    Average car: ~192g CO2 per km
    Average bus/train: ~50g CO2 per passenger-km
    """
    CAR_EMISSIONS_G_KM = 192
    PUBLIC_TX_EMISSIONS_G_KM = 50
    
    baseline_co2 = distance_km * CAR_EMISSIONS_G_KM
    new_co2 = distance_km * PUBLIC_TX_EMISSIONS_G_KM
    
    savings_g = baseline_co2 - new_co2
    
    return {
        "distance_km": round(distance_km, 2),
        "co2_emissions_car_g": round(baseline_co2, 2),
        "co2_emissions_transit_g": round(new_co2, 2),
        "co2_saved_g": round(savings_g, 2),
        "message": f"You saved approximately {round(savings_g)}g of CO2 using public transport!"
    }
