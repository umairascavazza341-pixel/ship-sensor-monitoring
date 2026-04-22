import pandas as pd
import matplotlib.pyplot as plt

class ShipSensorDataLoader:
    def __init__(self, file_path):
        self.file_path = file_path

    def load_data(self):
        # Load the dataset
        df = pd.read_csv(self.file_path)
        return df

    def preprocess_data(self, df):
        # Preprocess the data (example: remove nulls, convert types)
        df.dropna(inplace=True)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        return df

    def visualize_data(self, df):
        # Simple visualization of sensor data
        plt.figure(figsize=(12, 6))
        plt.plot(df['timestamp'], df['sensor_value'])
        plt.title('Ship Sensor Time Series Data')
        plt.xlabel('Time')
        plt.ylabel('Sensor Value')
        plt.grid()
        plt.show()