import numpy as np

# Haversine formula to calculate distance
def haversine(lon1, lat1, lon2, lat2):

    R = 6371  # Earth radius in kilometers

    lon1, lat1, lon2, lat2 = map(
        np.radians, [lon1, lat1, lon2, lat2]
    )

    dlon = lon2 - lon1
    dlat = lat2 - lat1

    a = np.sin(dlat/2)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon/2)**2
    c = 2 * np.arcsin(np.sqrt(a))

    return R * c


def create_features(df):

    # Extract time features
    df["hour"] = df["pickup_datetime"].dt.hour
    df["day_of_week"] = df["pickup_datetime"].dt.dayofweek

    # Rush hour indicator
    df["rush_hour"] = df["hour"].apply(
        lambda x: 1 if (7 <= x <= 10 or 16 <= x <= 19) else 0
    )

    # Calculate distance
    df["distance_km"] = haversine(
        df["pickup_longitude"],
        df["pickup_latitude"],
        df["dropoff_longitude"],
        df["dropoff_latitude"],
    )

    # Convert categorical flag
    df["store_and_fwd_flag"] = df["store_and_fwd_flag"].map({"N": 0, "Y": 1})

    return df