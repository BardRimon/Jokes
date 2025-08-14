import pandas as pd


df = pd.read_csv("jokes.csv")
df.info()
print(df[df['rating'] == 30])
# print(df['rating'].unique())
