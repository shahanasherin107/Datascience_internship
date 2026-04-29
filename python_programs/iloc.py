import pandas as pd
data=pd.read_csv("data1.csv")
df=pd.DataFrame(data)
print(df.iloc[1])
print(df.iloc[1,4])
print(df.iloc[0:6])