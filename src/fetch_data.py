"""
fetch_data.py

This script downloads the Student Performance dataset from the UCI Machine Learning Repository
and saves it to the data/raw/ directory.
"""

import os
import requests
import zipfile
import io
import pandas as pd

# UCI dataset URL (direct download link for the zip file)
UCI_URL = "https://archive.ics.uci.edu/static/public/320/student+performance.zip"

# Define target directory
RAW_DATA_DIR = os.path.join("data", "raw")
os.makedirs(RAW_DATA_DIR, exist_ok=True)

def download_and_extract_zip(url, extract_to):
    """
    Download a zip file from a URL and extract its contents.
    """
    print(f"Downloading from {url}...")
    response = requests.get(url)
    response.raise_for_status()  # Raise an error if download failed
    
    with zipfile.ZipFile(io.BytesIO(response.content)) as z:
        print("Extracting files...")
        z.extractall(extract_to)
        print(f"Extracted to {extract_to}")
        for name in z.namelist():
            print(f" - {name}")

def main():
    # Check if file already exists
    expected_file = os.path.join(RAW_DATA_DIR, "student-mat.csv")
    if os.path.exists(expected_file):
        print(f"Dataset already exists at {expected_file}")
        overwrite = input("Overwrite? (y/N): ").strip().lower()
        if overwrite != 'y':
            print("Exiting.")
            return

    download_and_extract_zip(UCI_URL, RAW_DATA_DIR)
    
    # The zip contains two CSV files: student-mat.csv and student-por.csv
    # Optionally, load and display a quick summary
    mat_path = os.path.join(RAW_DATA_DIR, "student-mat.csv")
    if os.path.exists(mat_path):
        df = pd.read_csv(mat_path)
        print(f"\nSuccessfully loaded {mat_path}")
        print(f"Shape: {df.shape}")
        print(f"Columns: {list(df.columns)[:5]}... (truncated)")
    else:
        print(f"Warning: Expected file {mat_path} not found after extraction.")

if __name__ == "__main__":
    main()