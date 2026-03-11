import sys
import os

# Add src folder to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

# Import files from src folder
from data_preprocessing import load_data
from feature_engineering import create_features
from model_training import train_model
from evaluate_model import evaluate


def main():

    df = load_data("data/NYC.csv")

    df = create_features(df)

    model, X_test, y_test = train_model(df)

    evaluate(model, X_test, y_test)


if __name__ == "__main__":
    main()