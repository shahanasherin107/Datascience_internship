import pandas as pd
data=pd.read_csv("data1.csv")
df=pd.DataFrame(data)
#print(df[["First","Salary"]])
#print(df[df["Salary"]==52000])
#print(df.sort_index(axis=1,ascending=True))     column based sorting
print(df.sort_values(by="Salary",ascending=False))
