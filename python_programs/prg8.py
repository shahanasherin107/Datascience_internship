import pandas as pd

data_iqr = {
    'sales': [120, 130, 125, 140, 135, 128, 132, 500, 520, 118,
              122, 127, 129, 131, 134, 136, 138, 121, 119, 600]
}

df_iqr = pd.DataFrame(data_iqr)
#print(df_iqr)
mean=df_iqr['sales'].mean()
#print(mean)
sd=df_iqr['sales'].std()
#print(sd)
df_iqr['zscore']=(df_iqr['sales']-mean)/sd
outliers=df_iqr[df_iqr['zscore'].abs()>2]
print(outliers)