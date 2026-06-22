import pandas as pd

df = pd.read_csv("books.csv")
df.to_excel("books.xlsx", index=False)

print("books.xlsx created successfully!")