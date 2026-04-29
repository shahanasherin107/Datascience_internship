import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("bank.csv")

X = df[["Salary"]]
Y = df["Bonus"]

model = LinearRegression()
model.fit(X, Y)

# prediction
new_data = pd.DataFrame([[10000000]], columns=["Salary"])
prediction = model.predict(new_data)

print("Predicted Bonus:", prediction)