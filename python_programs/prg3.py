import pandas as pd
df=pd.DataFrame({
    "fruits":["apple","banana","orenge"],
    "stock":[5,7,8],
    "price":[125,35,65]
})
# print(df)
# print(df["price"].max())
# print(df["price"].min())
print(df.describe())