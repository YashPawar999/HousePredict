import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("BostonHousing.csv")

# Features & Target
X = df.drop("medv", axis=1)   # medv = price
y = df["medv"]

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Accuracy
score = model.score(X_test, y_test)
print("Model Accuracy (R²):", round(score, 2))

# Predict
sample = X.iloc[0].values.reshape(1, -1)
prediction = model.predict(sample)

print("Sample Predicted Price:", prediction[0])