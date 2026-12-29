import pandas as pd
import os

folder = "dataset/cleaned"

for file in os.listdir(folder):
    if file.endswith(".csv"):
        df = pd.read_csv(os.path.join(folder, file))

        print("\n==========================")
        print("FILE:", file)
        print("Shape:", df.shape)
        print("Missing values:", df.isnull().sum().sum())
        print("Duplicate rows:", df.duplicated().sum())