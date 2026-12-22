import pandas as pd
import numpy as np
import os

# Set random seed for reproducibility
np.random.seed(42)

# Number of samples
n_samples = 1000

# Generate features
area = np.random.randint(500, 3500, n_samples)          # Square feet
bedrooms = np.random.randint(1, 6, n_samples)           # Number of bedrooms
bathrooms = np.random.randint(1, 4, n_samples)          # Number of bathrooms
age = np.random.randint(0, 50, n_samples)               # Age of house in years
location_score = np.random.uniform(1, 10, n_samples)    # Location desirability (1-10)

# Generate target (price) with a linear relationship plus noise
# Base price formula: area * 150 + bedrooms * 5000 + bathrooms * 3000 - age * 1000 + location * 10000
price = (area * 150 +
         bedrooms * 5000 +
         bathrooms * 3000 -
         age * 1000 +
         location_score * 10000 +
         np.random.normal(0, 20000, n_samples))  # Add noise

# Ensure prices are positive
price = np.abs(price)

# Create DataFrame
df = pd.DataFrame({
    'area': area,
    'bedrooms': bedrooms,
    'bathrooms': bathrooms,
    'age': age,
    'location_score': location_score,
    'price': price
})

# Save to CSV
os.makedirs('data', exist_ok=True)
df.to_csv('data/house_data.csv', index=False)

print(f"Dataset generated with {len(df)} samples.")
print(df.head())
print(f"\nSaved to data/house_data.csv")