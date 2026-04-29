import pandas as pd

df = pd.DataFrame({
    'A': [1, 2, None],
    'B': [None, 5, 6]
})

df_filled = df.fillna(0)