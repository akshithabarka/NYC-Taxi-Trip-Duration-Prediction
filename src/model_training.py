from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import numpy as np

def train_model(df):

    features = [
        'vendor_id','passenger_count','pickup_longitude',
        'pickup_latitude','dropoff_longitude','dropoff_latitude',
        'store_and_fwd_flag','distance_km','hour','day_of_week','rush_hour'
    ]

    df['log_trip_duration'] = np.log1p(df['trip_duration'])

    X = df[features]
    y = df['log_trip_duration']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LinearRegression()
    model.fit(X_train, y_train)

    return model, X_test, y_test