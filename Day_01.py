import pandas as pd

# 1. Creating a Series (1D)
marks = pd.Series([85, 92, 78], index=["Math", "Python", "SQL"])
print("--- Series ---")
print(marks)
print("\nPython Marks:", marks["Python"])

# 2. Creating a DataFrame (2D) from a dictionary
data = {
    "Name": ["Aman", "Riya", "Kabir"],
    "Age": [22, 21, 23],
    "City": ["Lucknow", "Delhi", "Varanasi"]
}

df = pd.DataFrame(data)
print("\n--- DataFrame ---")
print(df)

# Basic inspection
print("\nShape (rows, columns):", df.shape)
print("Columns:", df.columns.tolist())