import numpy as np
import pandas as pd
import datetime

def generate_normal_segments():
    # Your implementation here
    pass

def generate_bearing_faults():
    # Your implementation here
    pass

def generate_fuel_leaks():
    # Your implementation here
    pass

def generate_cooling_system_faults():
    # Your implementation here
    pass

def generate_vibration_abnormalities():
    # Your implementation here
    pass

def generate_sensor_drift():
    # Your implementation here
    pass

def generate_oil_pressure_faults():
    # Your implementation here
    pass

def generate_ship_sensor_data(rows=15000):
    timestamps = pd.date_range(start=datetime.datetime.now(), periods=rows, freq='S')
    data = {
        'timestamp': timestamps,
        'engine_rpm': np.random.rand(rows) * 2000,
        'fuel_consumption': np.random.rand(rows) * 100,
        'engine_temp': np.random.rand(rows) * 100,
        'coolant_temp': np.random.rand(rows) * 100,
        'oil_pressure': np.random.rand(rows) * 100,
        'vibration_x': np.random.rand(rows) * 10,
        'vibration_y': np.random.rand(rows) * 10,
        'vibration_z': np.random.rand(rows) * 10,
        'bearing_temp': np.random.rand(rows) * 100,
        'main_engine_load': np.random.rand(rows) * 100,
        'fuel_tank_level': np.random.rand(rows) * 100,
        'coolant_level': np.random.rand(rows) * 100,
        'speed_knots': np.random.rand(rows) * 30,
        'heading': np.random.rand(rows) * 360,
        'latitude': np.random.uniform(-90, 90, rows),
        'longitude': np.random.uniform(-180, 180, rows),
        'wave_height': np.random.rand(rows) * 5,
        'wind_speed': np.random.rand(rows) * 50,
        'fault_label': np.random.choice(['normal', 'bearing_fault', 'fuel_leak', 'cooling_fault', 'vibration_abnormality', 'sensor_drift', 'oil_pressure_fault'], rows)
    }
    return pd.DataFrame(data)

# Example usage
# dataset = generate_ship_sensor_data()
# dataset.to_csv('ship_sensor_data.csv', index=False)