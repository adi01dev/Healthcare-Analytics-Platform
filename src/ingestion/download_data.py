import os
import zipfile
from kaggle.api.kaggle_api_extended import KaggleApi

# Configuration
DATASET = "pranoyaryal/hospital-charges-for-inpatients"
RAW_DATA_PATH = os.path.join(os.getcwd(), "data", "raw")

def download_data():
    """
    Authenticates with Kaggle and downloads the specified dataset.
    """
    print(f"Authenticating with Kaggle...")
    try:
        api = KaggleApi()
        api.authenticate()
    except Exception as e:
        print(f"Error authenticating with Kaggle: {e}")
        print("Ensure you have your kaggle.json in ~/.kaggle/ or set KAGGLE_USERNAME and KAGGLE_KEY environment variables.")
        return

    print(f"Downloading {DATASET} to {RAW_DATA_PATH}...")
    if not os.path.exists(RAW_DATA_PATH):
        os.makedirs(RAW_DATA_PATH)

    try:
        api.dataset_download_files(DATASET, path=RAW_DATA_PATH, unzip=True)
        print("Download and extraction complete.")
    except Exception as e:
        print(f"Failed to download dataset: {e}")

if __name__ == "__main__":
    download_data()
