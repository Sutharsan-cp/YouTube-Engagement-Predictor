# Quick test script to verify the model training works
# Uses a small subset of data for fast testing

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
import pickle
import time

print("Loading data...")
import os

# Handle path whether running from model/ or root directory
if os.path.exists("../dataset/data_final.csv"):
    data_path = "../dataset/data_final.csv"
elif os.path.exists("dataset/data_final.csv"):
    data_path = "dataset/data_final.csv"
else:
    raise FileNotFoundError("Cannot find data_final.csv. Please run from project root or model directory.")

df = pd.read_csv(data_path)

# Use only 1000 samples for quick testing
df_small = df.sample(n=1000, random_state=42).reset_index(drop=True)

continous_name = ['viewCount', 'commentCount', 'dislikeCount', 
                 'viewCount/video_month_old', 'subscriberCount/videoCount']

X = df_small[continous_name]
Y = df_small.likeCount

print(f"Training Set Shape: {X.shape}")
print(f"Testing Set Shape: {Y.shape}")

print("\nTraining model (small dataset for testing)...")
start_time = time.time()

# Smaller parameters for faster training
clf = RandomForestRegressor(n_estimators=50, max_depth=15, 
                           min_samples_split=10, min_samples_leaf=2,
                           random_state=42)

clf.fit(X, Y)

print(f"\nTraining completed in {time.time() - start_time:.2f} seconds")
print(f"Feature Importance: {clf.feature_importances_}")

# Test prediction
sample_pred = clf.predict(X[:5])
print(f"\nSample predictions: {sample_pred}")
print(f"Actual values: {Y[:5].values}")

# Calculate R² score
score = clf.score(X, Y)
print(f"\nR² Score on training data: {score:.4f}")

print("\n✅ Model training test successful!")
