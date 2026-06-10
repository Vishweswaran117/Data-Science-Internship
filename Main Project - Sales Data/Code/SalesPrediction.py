import pandas as pd
import os

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# -----------------------------
# Load Cleaned Dataset
# -----------------------------

current_dir = os.path.dirname(__file__)

file_path = os.path.join(
    current_dir,
    "..",
    "Data",
    "cleaned_salesdata.csv"
)

df = pd.read_csv(file_path)

print("Dataset Loaded Successfully!")

# -----------------------------
# Convert Date
# -----------------------------

df['Date'] = pd.to_datetime(df['Date'])

# Extract Features
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['Day'] = df['Date'].dt.day

# -----------------------------
# Encode Product Name
# -----------------------------

encoder = LabelEncoder()

df['Product_Name'] = encoder.fit_transform(
    df['Product_Name']
)

# -----------------------------
# Features and Target
# -----------------------------

X = df[['Product_Name', 'Quantity', 'Year', 'Month', 'Day']]

# Predict Price
y = df['Price']

# -----------------------------
# Split Dataset
# -----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# -----------------------------
# Train Model
# -----------------------------

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# -----------------------------
# Predictions
# -----------------------------

y_pred = model.predict(X_test)

# -----------------------------
# Evaluation
# -----------------------------

mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nModel Evaluation")
print("------------------")
print("Mean Absolute Error:", round(mae, 2))
print("R2 Score:", round(r2, 2))

# -----------------------------
# Sample Prediction
# -----------------------------

sample = [[0, 25, 2026, 6, 15]]

prediction = model.predict(sample)

print("\nPredicted Price:")
print(round(prediction[0], 2))