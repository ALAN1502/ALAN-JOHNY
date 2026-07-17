import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 22],
    "City": ["New York", "London", "Paris"]
}

df = pd.DataFrame(data)

print(df)

print("\nDataFrame Information:")
print(df.info())