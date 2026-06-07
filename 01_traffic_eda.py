import pandas as pd

def preprocess_traffic_data(file_path):
    """
    Loads traffic logs across the 4 junctions and creates cyclical time features 
    along with holiday adjustments.
    """
    # Load your smart city dataset
    df = pd.read_csv(file_path)
    
    # Ensure standard datetime index configuration
    df['DateTime'] = pd.to_datetime(df['DateTime'])
    df.set_index('DateTime', inplace=True)
    
    # Feature Engineering: Extract time markers
    df['hour'] = df.index.hour
    df['day_of_week'] = df.index.dayofweek
    df['day_of_month'] = df.index.day
    df['month'] = df.index.month
    df['is_weekend'] = df['day_of_week'].apply(lambda x: 1 if x >= 5 else 0)
    
    # Placeholder for holiday mapping (Critical for Project 9)
    # In a real workflow, merge this with a custom list of Indian national/festive holidays
    df['is_holiday'] = 0  
    
    return df

print("Traffic preprocessing framework ready.")