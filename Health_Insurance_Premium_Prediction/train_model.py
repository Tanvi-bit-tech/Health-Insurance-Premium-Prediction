from pathlib import Path
import pickle
import pandas as pd
from sklearn.linear_model import LinearRegression

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "Health_insurance.csv"
MODEL_PATH = BASE_DIR / "model_insurance.pkl"

# Put your Health_insurance.csv file in this project folder first.
df = pd.read_csv(DATA_PATH)

df["sex"] = df["sex"].map({"female": 1, "male": 0})
df["smoker"] = df["smoker"].map({"yes": 1, "no": 0})

X = df[["age", "sex", "bmi", "children", "smoker"]]
y = df["charges"]

model = LinearRegression()
model.fit(X, y)

with open(MODEL_PATH, "wb") as file:
    pickle.dump(model, file)

print("Model trained and saved to:", MODEL_PATH)
print("R-squared on training data:", round(model.score(X, y), 4))
