import pandas as pd
df = pd.read_csv("read.csv")
print("First Row:")
print(df.head(1))
print("\nLast Row:")
print(df.tail(1))