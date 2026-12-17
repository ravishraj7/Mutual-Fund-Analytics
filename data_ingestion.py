import pandas as pd
from pathlib import Path

# Folder containing the original datasets
data_folder = Path("data/raw")

# Find all CSV files
csv_files = list(data_folder.glob("*.csv"))

print("Mutual Fund Analytics Project")
print("-" * 40)
print("Total CSV files found:", len(csv_files))

# Load and check each dataset
for file in csv_files:
    print("\nDataset Name:", file.name)

    try:
        df = pd.read_csv(file)

        print("Rows and Columns:", df.shape)
        print("\nFirst five records:")
        print(df.head())

        print("\nMissing values:")
        print(df.isnull().sum())

        print("\nDuplicate records:")
        print(df.duplicated().sum())

    except Exception as error:
        print("Unable to load dataset:", error)

print("\nData ingestion process completed.")