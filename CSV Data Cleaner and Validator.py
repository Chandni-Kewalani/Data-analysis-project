
# Import required libraries
import pandas as pd
import argparse
import sys

# Create argument parser object
parser = argparse.ArgumentParser(description="CSV Data Validator and Cleaner")

# Input and output file arguments
parser.add_argument("input_file", help="Path of input CSV file")
parser.add_argument("output_file", help="Path of output CSV file")

# If no arguments provided, show helpful message
if len(sys.argv) == 1:
    print("Please provide input and output CSV files.")
    print("Example: python script.py input.csv output.csv")
    sys.exit()

# Parse arguments
args = parser.parse_args()

try:
    # Read CSV file
    df = pd.read_csv(args.input_file)

    # Report list
    report = []

    # Missing values
    missing_values = df.isnull().sum().sum()
    report.append(f"Missing values found: {missing_values}")

    # Fill missing values
    df = df.fillna("Unknown")

    # Duplicates
    duplicates = df.duplicated().sum()
    df = df.drop_duplicates()
    report.append(f"Duplicate rows removed: {duplicates}")

    # Date column cleaning
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df["Date"] = df["Date"].dt.strftime("%Y-%m-%d")
        report.append("Date column standardized to YYYY-MM-DD")

    # Age column cleaning
    if "Age" in df.columns:
        df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
        invalid_age = df["Age"].isnull().sum()
        df["Age"] = df["Age"].fillna(0)
        report.append(f"Invalid Age values fixed: {invalid_age}")

    # Save cleaned file
    df.to_csv(args.output_file, index=False)

    # Print report
    print("\n===== DATA CLEANING REPORT =====")
    for item in report:
        print(item)

    print(f"\nCleaned file saved as: {args.output_file}")

# Error handling
except FileNotFoundError:
    print("Error: Input file not found.")

except Exception as e:
    print("Unexpected Error:", e)
