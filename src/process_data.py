import pandas as pd
import numpy as np
import os
import requests

# --- Configuration ---
DATA_URL = "https://covid.ourworldindata.org/data/owid-covid-data.csv"
LOCAL_DATA_FILE = "data/owid-covid-data.csv"
OUTPUT_FILE = "data/covid_data_cleaned.csv"

def fetch_data():
    """
    Attempts to fetch data from the URL.
    If fails, checks for a local file.
    Returns a DataFrame or None.
    """
    print(f"Attempting to fetch data from {DATA_URL}...")
    try:
        # Try to download the file directly using requests first to handle network errors gracefully
        response = requests.get(DATA_URL, timeout=10)
        response.raise_for_status()

        # Save the content to a local file
        os.makedirs(os.path.dirname(LOCAL_DATA_FILE), exist_ok=True)
        with open(LOCAL_DATA_FILE, 'wb') as f:
            f.write(response.content)

        print("Data downloaded and saved locally.")
        return pd.read_csv(LOCAL_DATA_FILE)
    except Exception as e:
        print(f"Warning: Could not download data from URL directly. Error: {e}")

        # Check if a local file exists (e.g., manually downloaded or pre-existing)
        if os.path.exists(LOCAL_DATA_FILE):
            print(f"Found local file at {LOCAL_DATA_FILE}. Using it.")
            return pd.read_csv(LOCAL_DATA_FILE)
        else:
            print("Error: No local data file found. Please download the dataset manually.")
            print(f"Download link: {DATA_URL}")
            print(f"Save it as: {LOCAL_DATA_FILE}")
            return None

def process_data():
    """
    Main function to process the COVID-19 data.
    """
    df = fetch_data()

    if df is None:
        return

    print("Processing data...")

    # --- Data Selection ---
    # Select relevant columns for the dashboard
    relevant_columns = [
        'iso_code', 'continent', 'location', 'date',
        'total_cases', 'new_cases',
        'total_deaths', 'new_deaths',
        'total_vaccinations', 'people_fully_vaccinated',
        'population'
    ]

    # Check if columns exist (in case source schema changes)
    existing_columns = [col for col in relevant_columns if col in df.columns]

    # Identify missing columns
    missing_cols = set(relevant_columns) - set(existing_columns)
    if missing_cols:
        print(f"Warning: The following columns are missing from the dataset: {missing_cols}")

    df = df[existing_columns].copy()

    # --- Data Cleaning ---

    # 1. Filter out aggregations
    # OWID includes data for continents and income groups (where 'continent' is NaN)
    if 'continent' in df.columns:
        df_clean = df.dropna(subset=['continent']).copy()
    else:
        df_clean = df.copy()

    # 2. Sort Data
    # Ensure data is sorted by location and date for correct time-series processing
    if 'date' in df_clean.columns:
        df_clean['date'] = pd.to_datetime(df_clean['date'])
        df_clean.sort_values(by=['location', 'date'], inplace=True)

    # 3. Handle Missing Values

    # Daily counts: Fill NaN with 0 (no report usually means 0 new cases/deaths)
    cols_to_fill_zero = ['new_cases', 'new_deaths']
    for col in cols_to_fill_zero:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].fillna(0)

    # Cumulative counts: Forward fill (propagate last valid observation)
    # This handles days where countries didn't report cumulative totals
    cols_to_ffill = ['total_cases', 'total_deaths', 'total_vaccinations', 'people_fully_vaccinated']
    for col in cols_to_ffill:
        if col in df_clean.columns:
             # Group by location to ensure we don't fill across different countries
             # Fill remaining NaNs with 0 (for the beginning of the series)
            df_clean[col] = df_clean.groupby('location')[col].ffill().fillna(0)

    # --- Feature Engineering ---

    # Calculate Vaccination Rate (People Fully Vaccinated / Population)
    if 'people_fully_vaccinated' in df_clean.columns and 'population' in df_clean.columns:
        # Convert to numeric, forcing errors to NaN
        df_clean['people_fully_vaccinated'] = pd.to_numeric(df_clean['people_fully_vaccinated'], errors='coerce').fillna(0)
        df_clean['population'] = pd.to_numeric(df_clean['population'], errors='coerce')

        df_clean['vaccination_rate'] = (df_clean['people_fully_vaccinated'] / df_clean['population']) * 100
        # Handle potential division by zero or infinite values
        df_clean['vaccination_rate'] = df_clean['vaccination_rate'].replace([np.inf, -np.inf], 0).fillna(0)

        # Round to 2 decimal places
        df_clean['vaccination_rate'] = df_clean['vaccination_rate'].round(2)

    # --- Export ---
    print(f"Saving cleaned data to {OUTPUT_FILE}...")
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    df_clean.to_csv(OUTPUT_FILE, index=False)
    print("Data processing complete. The file is ready for Power BI.")

if __name__ == "__main__":
    process_data()
