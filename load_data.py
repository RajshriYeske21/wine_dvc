import pandas as pd

df = pd.read_csv("data/winequality-red.csv")

print("Number of rows:", df.shape[0])
print("Number of columns:", df.shape[1])
print("\nFirst 5 rows:")
print(df.head())
print("\nDataset info:")
print(df.info())
