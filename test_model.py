import joblib
import numpy as np

# Load model
model = joblib.load('model/house_model.pkl')

# Sample test cases: [area, bedrooms, bathrooms, age, location_score]
test_cases = [
    [1500, 3, 2, 10, 7.5],
    [2500, 4, 3, 5, 9.0],
    [800, 2, 1, 30, 4.0],
    [3000, 5, 4, 2, 8.5],
]

print("Model Test Predictions:")
print("-" * 50)
for case in test_cases:
    features = np.array([case])
    prediction = model.predict(features)[0]
    print(f"Input: area={case[0]}, beds={case[1]}, baths={case[2]}, age={case[3]}, loc={case[4]}")
    print(f"Predicted Price: ${prediction:,.2f}\n")