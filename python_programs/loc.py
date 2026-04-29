import pandas as pd
data=pd.read_csv("data1.csv")
df=pd.DataFrame(data)
print(df.loc[1])
print(df.loc[4,'First'])
print(df.loc[0:6])