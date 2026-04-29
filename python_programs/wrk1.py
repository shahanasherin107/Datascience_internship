import pandas as pd

data_z = {
    'Marks': [45, 50, 52, 48, 49, 51, 47, 46, 53, 54,
              50, 49, 48, 47, 46, 52, 51, 50, 49, 95]
}

df_z = pd.DataFrame(data_z)
#print(df_z)
mean=df_z['Marks'].mean()
#print(mean)
sd=df_z['Marks'].std()
#print(sd)
df_z['zscore']=(df_z['Marks']-mean)/sd
#print(df)
outliers=df_z[df_z['zscore'].abs()>2]
print(outliers)
