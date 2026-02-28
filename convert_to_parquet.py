import pandas as pd
import os

CURRENT_FOLDER = os.path.dirname(os.path.abspath(__file__))

csv_path = os.path.join(CURRENT_FOLDER, "your_cleaned_dataset.csv")
parquet_path = os.path.join(CURRENT_FOLDER, "your_cleaned_dataset.parquet")

print("Reading CSV...")
df = pd.read_csv(csv_path)

print("Saving Parquet...")
df.to_parquet(parquet_path, index=False)

print("Saved at:", parquet_path)
