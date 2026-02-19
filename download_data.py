"""Download Salary_Data.csv if not present locally."""
import os
import urllib.request

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
DATA_URL = "https://raw.githubusercontent.com/krishnaik06/simple-Linear-Regression/master/Salary_Data.csv"
DATA_FILE = os.path.join(DATA_DIR, "Salary_Data.csv")


def download_data():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(DATA_FILE):
        print("Downloading Salary_Data.csv...")
        urllib.request.urlretrieve(DATA_URL, DATA_FILE)
        print(f"Saved to {DATA_FILE}")
    else:
        print(f"Data already exists at {DATA_FILE}")


if __name__ == "__main__":
    download_data()
