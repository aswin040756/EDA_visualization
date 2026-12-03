
import pandas as pd
from pathlib import Path

def analyze_data(df):

    print("\n========== FIRST 5 ROWS ==========")
    print(df.head())

    print("\n========== DATASET SHAPE ==========")
    print(df.shape)

    print("\n========== DATA INFORMATION ==========")
    print(df.info())

    print("\n========== STATISTICAL SUMMARY ==========")
    print(df.describe())

    print("\n========== MISSING VALUES ==========")
    print(df.isnull().sum())

    print("\n========== DUPLICATE ROWS ==========")
    print(df.duplicated().sum())

    print("\n========== SPECIES COUNT ==========")
    print(df["species"].value_counts())

    numerical_data = df.drop(columns=["species"])

    correlation = numerical_data.corr()

    print("\n========== CORRELATION TABLE ==========")
    print(correlation)

    output_folder = Path("outputs")
    output_folder.mkdir(exist_ok=True)

    correlation.to_csv(
        output_folder / "correlation.csv"
    )

    print("\nCorrelation table saved successfully!")

    features = list(numerical_data.columns)
    target = "species"

    print("\n========== PREDICTION FEATURES ==========")
    print(features)

    print("\nTarget variable:", target)
