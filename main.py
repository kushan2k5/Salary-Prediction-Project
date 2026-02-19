"""
Salary Prediction Using Linear Regression
=========================================
Predicting salaries based on years of experience.
"""
import os
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Paths
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(PROJECT_ROOT, "data", "Salary_Data.csv")
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "outputs")
DATA_URL = "https://raw.githubusercontent.com/krishnaik06/simple-Linear-Regression/master/Salary_Data.csv"


def load_data():
    """Load dataset from data/ or URL."""
    if os.path.exists(DATA_PATH):
        return pd.read_csv(DATA_PATH)
    import urllib.request
    print("Data not found locally. Downloading...")
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    urllib.request.urlretrieve(DATA_URL, DATA_PATH)
    return pd.read_csv(DATA_PATH)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Load data
    salary_df = load_data()
    print(salary_df.head(10))
    print(salary_df.info())

    # Prepare features and target
    X = salary_df[["YearsExperience"]]
    y = salary_df["Salary"]

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # StandardScaler normalization
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # Train model
    model = LinearRegression()
    model.fit(X_train_scaled, y_train)
    y_pred = model.predict(X_test_scaled)

    # Evaluation
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    print("\nEvaluation Metrics")
    print("-" * 30)
    print(f"MSE:      {mse:,.2f}")
    print(f"RMSE:     {np.sqrt(mse):,.2f}")
    print(f"R² Score: {r2:.4f}")

    # Correlation heatmap
    plt.figure(figsize=(7, 5))
    sns.heatmap(
        salary_df.corr(),
        annot=True,
        cmap="coolwarm",
        center=0,
        fmt=".2f",
        square=True,
        linewidths=1,
        cbar_kws={"shrink": 0.8},
    )
    plt.title("Correlation Heatmap: Years of Experience vs Salary", fontsize=12)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "correlation_heatmap.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print(f"\nSaved: {OUTPUT_DIR}/correlation_heatmap.png")

    # Regression plot
    X_line = np.linspace(X["YearsExperience"].min(), X["YearsExperience"].max(), 100).reshape(-1, 1)
    X_line_scaled = scaler.transform(X_line)
    y_line = model.predict(X_line_scaled)

    plt.figure(figsize=(9, 6))
    plt.scatter(X, y, color="#2E86AB", alpha=0.7, s=80, edgecolors="white", linewidth=0.5, label="Actual Data")
    plt.plot(X_line, y_line, color="#E94F37", linewidth=3, label="Regression Line")
    plt.xlabel("Years of Experience", fontsize=12)
    plt.ylabel("Salary ($)", fontsize=12)
    plt.title("Salary vs Years of Experience with Regression Line", fontsize=14)
    plt.legend(loc="lower right", fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "regression_plot.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print(f"Saved: {OUTPUT_DIR}/regression_plot.png")


if __name__ == "__main__":
    main()
