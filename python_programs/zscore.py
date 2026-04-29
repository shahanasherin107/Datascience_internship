import pandas as pd
data=[10,12,14,15,18,20,22,100]
df=pd.DataFrame(data,columns=['x'])
#print(df)
mean=df['x'].mean()
#print(mean)
sd=df['x'].std()
#print(sd)
df['zscore']=(df['x']-mean)/sd
#print(df)
outliers=df[df['zscore'].abs()>2]
print(outliers)
