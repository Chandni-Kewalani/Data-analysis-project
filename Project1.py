# Import pandas library for data processing
import pandas as pd

# Import argparse for command-line arguments
import argparse

# Create argument parser object
parser = argparse.ArgumentParser(description="CSV Data Validator and Cleaner")

# Input CSV file argument
parser.add_argument("input_file", help="Path of input CSV file")

# Output CSV file argument
parser.add_argument("output_file", help="Path of output CSV file")

# Read command-line arguments
args = parser.parse_args()

try:
    # Read CSV file into DataFrame
    df = pd.read_csv(args.input_file)

    # Create empty list to store report messages
    report = []

    # Count all missing values in dataset
    missing_values = df.isnull().sum().sum()

    # Add missing value count to report
    report.append(f"Missing values found: {missing_values}")

    # Replace missing values with 'Unknown'
    df.fillna("Unknown", inplace=True)

    # Count duplicate rows
    duplicates = df.duplicated().sum()

    # Remove duplicate rows
    df.drop_duplicates(inplace=True)

    # Add duplicate information to report
    report.append(f"Duplicate rows removed: {duplicates}")

    # Check if Date column exists
    if "Date" in df.columns:

        # Convert dates to standard format YYYY-MM-DD
        df["Date"] = pd.to_datetime(
            df["Date"],
            errors="coerce"
        ).dt.strftime("%Y-%m-%d")

        # Add date formatting message to report
        report.append("Date format standardized")

    # Check if Age column exists
    if "Age" in df.columns:

        # Count invalid numeric values
        invalid_age = pd.to_numeric(
            df["Age"],
            errors="coerce"
        ).isnull().sum()

        # Convert Age column to numeric values
        df["Age"] = pd.to_numeric(
            df["Age"],
            errors="coerce"
        )

        # Replace invalid numeric values with 0
        df["Age"] = df["Age"].fillna(0)

        # Add numeric validation information to report
        report.append(f"Invalid Age values fixed: {invalid_age}")

    # Save cleaned data into output CSV file
    df.to_csv(args.output_file, index=False)

    # Print report heading
    print("\n===== DATA CLEANING REPORT =====")

    # Print each report message
    for item in report:
        print(item)

    # Print success message
    print(f"\nCleaned file saved as: {args.output_file}")

# Handle file not found error
except FileNotFoundError:
    print("Error: Input file not found.")

# Handle all other errors
except Exception as e:
    print("Error:", e)
