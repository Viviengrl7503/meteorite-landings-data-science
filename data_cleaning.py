# Data loading and cleaning module for the Meteorite Landings dataset
# Follows the coding conventions required by Final_project.pdf

import pandas as pd


# Function for reading a CSV file into a pandas DataFrame
# Input: file_path (str) - the path to the raw CSV file
# Output: df (pd.DataFrame) - the loaded raw dataframe
def load_data(file_path):
    # Read the CSV dataset using pandas
    df = pd.read_csv(file_path)
    return df


# Function to clean the Meteorite Landings dataset and remove invalid records
# Input: df (pd.DataFrame) - the raw meteorite landings dataframe
# Output: df_clean (pd.DataFrame) - the cleaned dataframe ready for analysis
def clean_data(df):
    # Work on a copy to avoid modifying the original dataframe in place
    df_clean = df.copy()

    # Drop the 'GeoLocation' column because it is redundant with 'reclat' and 'reclong'
    if "GeoLocation" in df_clean.columns:
        df_clean = df_clean.drop(columns=["GeoLocation"])

    # Drop rows with missing values in essential analytical, temporal, or spatial columns
    df_clean = df_clean.dropna(subset=["mass", "year", "reclat", "reclong"])

    # Remove rows with impossible future years (e.g., 2101, 2501)
    df_clean = df_clean[df_clean["year"] <= 2026]

    # Convert year from float to integer for cleaner temporal analysis
    df_clean["year"] = df_clean["year"].astype(int)

    # Remove rows with non-positive mass (0 g or negative values are measurement errors)
    df_clean = df_clean[df_clean["mass"] > 0]

    # Remove rows with (0, 0) coordinates (placeholder used for unknown locations in the NASA dataset)
    df_clean = df_clean[~((df_clean["reclat"] == 0) & (df_clean["reclong"] == 0))]

    # Keep only valid geographic coordinates (latitude in [-90, 90], longitude in [-180, 180])
    df_clean = df_clean[
        df_clean["reclat"].between(-90, 90) & df_clean["reclong"].between(-180, 180)
    ]

    # Remove duplicate meteorite IDs if any exist
    df_clean = df_clean.drop_duplicates(subset=["id"])

    # Reset index after filtering rows
    df_clean = df_clean.reset_index(drop=True)
    return df_clean


# Function to save the cleaned DataFrame to a CSV file
# Input: df (pd.DataFrame) - cleaned dataframe; output_path (str) - destination CSV path
# Output: None (writes the CSV file to disk)
def save_clean_data(df, output_path):
    # Export dataframe without the pandas index column
    df.to_csv(output_path, index=False)


# Main block to execute the data cleaning pipeline
if __name__ == "__main__":
    raw_path = "archive/meteorite-landings.csv"
    clean_path = "archive/meteorite-landings-clean.csv"

    # Step 1: Load raw data
    raw_df = load_data(raw_path)
    print(f"Raw dataset shape: {raw_df.shape}")

    # Step 2: Clean data
    cleaned_df = clean_data(raw_df)
    print(f"Cleaned dataset shape: {cleaned_df.shape}")
    print(f"Rows removed: {len(raw_df) - len(cleaned_df)}")
    print(f"Remaining missing values:\n{cleaned_df.isna().sum()}")

    # Step 3: Save cleaned dataset
    save_clean_data(cleaned_df, clean_path)
    print(f"Saved cleaned dataset to {clean_path}")
