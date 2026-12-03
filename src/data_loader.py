
import pandas as pd

def load_data():

    file_path = "data/iris.csv"

    df = pd.read_csv(file_path)

    print("Dataset loaded successfully!")

    print("\nDataset Shape:")
    print(df.shape)

    print("\nFirst 5 Records:")
    print(df.head())

    return df
