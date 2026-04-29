import pandas as pd
from sklearn.linear_model import LogisticRegression

# Step 1: Create dataset
data = {
    'Age': [25,30,35,40,45,50,28,38,42,33],
    'BMI': [22,25,28,30,32,35,24,29,31,27],
    'BloodPressure': [80,85,88,92,95,100,82,90,94,87],
    'Glucose': [90,100,110,120,130,140,95,115,125,105],
    'Disease': [0,0,0,1,1,1,0,1,1,0]
}

df = pd.DataFrame(data)

# Step 2: Define X (independent variables) and y (target)
X = df[['Age', 'BMI', 'BloodPressure', 'Glucose']]
y = df['Disease']

# Step 3: Train Logistic Regression model
model = LogisticRegression()
model.fit(X, y)

# Step 4: Get coefficients
print("Intercept (b0):", model.intercept_)
print("Coefficients (b1, b2, b3, b4):", model.coef_)

# Step 5: Predict probability
'''sample = [[40, 30, 92, 120]]
prob = model.predict_proba(sample)

print("Probability (No Disease, Disease):", prob)
print("Predicted Class:", model.predict(sample))'''