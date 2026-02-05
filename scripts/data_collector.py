import requests
import os

URL = "https://raw.githubusercontent.com/treselle-systems/customer_churn_analysis/master/WA_Fn-UseC_-Telco-Customer-Churn.csv"
OUTPUT_PATH = "churn_analysis/telco_churn.csv"

def download_data():
    print(f"Downloading dataset from {URL}...")
    response = requests.get(URL)
    if response.status_code == 200:
        with open(OUTPUT_PATH, 'wb') as f:
            f.write(response.content)
        print(f"Dataset saved to {OUTPUT_PATH}")
    else:
        print(f"Failed to download dataset. Status code: {response.status_code}")

if __name__ == "__main__":
    download_data()
