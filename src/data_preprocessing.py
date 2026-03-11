import pandas as pd

def load_data(path):
    df = pd.read_csv(path)

    df['pickup_datetime'] = pd.to_datetime(df['pickup_datetime'])
    df['dropoff_datetime'] = pd.to_datetime(df['dropoff_datetime'])

    return df