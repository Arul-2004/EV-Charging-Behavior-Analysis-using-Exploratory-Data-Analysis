import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_ev_data(num_samples=1000):
    locations = ['Downtown Hub', 'Suburban Mall', 'Highway Stop', 'Office Park', 'Residential Zone']
    vehicle_models = ['Model 3', 'Model Y', 'Leaf', 'Bolt', 'ID.4', 'Ionic 5']
    
    np.random.seed(42)
    
    data = []
    start_date = datetime(2024, 1, 1)
    
    for _ in range(num_samples):
        location = np.random.choice(locations)
        vehicle = np.random.choice(vehicle_models)
        
        # Random start time over a year
        random_days = np.random.randint(0, 365)
        random_hours = np.random.randint(0, 24)
        random_minutes = np.random.randint(0, 60)
        start_time = start_date + timedelta(days=random_days, hours=random_hours, minutes=random_minutes)
        
        # Charging duration based on location (synthetic logic)
        if location == 'Highway Stop':
            duration_mins = np.random.randint(15, 45) # Fast charging
        elif location == 'Residential Zone':
            duration_mins = np.random.randint(240, 600) # Slow charging
        else:
            duration_mins = np.random.randint(45, 180) # Medium charging
            
        end_time = start_time + timedelta(minutes=duration_mins)
        
        # Battery levels
        battery_start = np.random.randint(10, 50)
        energy_needed = np.random.randint(20, 60) # kWh
        battery_end = min(100, battery_start + (energy_needed / 75 * 100)) # Simplified
        
        # Cost calculation
        rate_per_kwh = {'Downtown Hub': 0.35, 'Suburban Mall': 0.25, 'Highway Stop': 0.45, 'Office Park': 0.20, 'Residential Zone': 0.15}
        cost = energy_needed * rate_per_kwh[location]
        
        data.append({
            'Session_ID': _,
            'Vehicle_Model': vehicle,
            'Location': location,
            'Start_Time': start_time,
            'End_Time': end_time,
            'Duration_Minutes': duration_mins,
            'Battery_Start_%': battery_start,
            'Battery_End_%': battery_end,
            'Energy_Consumed_kWh': energy_needed,
            'Cost_USD': round(cost, 2)
        })
        
    df = pd.DataFrame(data)
    df.to_csv('ev_charging_data.csv', index=False)
    print("Dataset 'ev_charging_data.csv' generated successfully.")

if __name__ == "__main__":
    generate_ev_data()
