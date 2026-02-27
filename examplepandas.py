import pandas as pd

data = {
    "Name": ["A", "B", "C"],
    "CGPA": [8.5, 6.5, 9.0]
}

df = pd.DataFrame(data)
# print(df)
# print(df.head())
# print(df.describe())
# print(df["CGPA"])
# df["Result"] = ["Pass", "Fail", "Pass"]
# print(df)
print(df.isnull())
df.fillna(0, inplace=True)
