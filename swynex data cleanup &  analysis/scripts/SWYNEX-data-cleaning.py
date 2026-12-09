# SWYNEX Internship - Task 2
# Dataset: GSE58135

import os

# Set the main project directory
PROJECT_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Change working directory to project folder
os.chdir(PROJECT_DIR)

print("Working directory:", os.getcwd())
import gzip
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import csv

# Check current working directory
print("Current working directory:")
print(os.getcwd())

# Check files inside data folder
print("\nFiles available in data folder:")

files = os.listdir("data")

for file in files:
    print(file)

# Check whether GEO dataset exists
file_path = os.path.join(
    "data",
    "GSE58135_series_matrix.txt.gz"
)

if os.path.exists(file_path):
    print("\nDataset found successfully!")

    print("File size:",
          round(os.path.getsize(file_path) / (1024 * 1024), 2),
          "MB")

else:
    print("\nDataset not found. Check the filename.")
    # STEP 2: Read the GEO dataset

file_path = os.path.join(
    "data",
    "GSE58135_series_matrix.txt.gz"
)

with gzip.open(file_path, "rt", encoding="utf-8") as file:

    lines = file.readlines()

print("\nDataset successfully opened!")

print("\nTotal number of lines:", len(lines))

print("\nFirst 25 lines of the dataset:\n")

for line in lines[:25]:
    print(line.strip())
    # STEP 3: Identify important GEO metadata fields

print("\nIMPORTANT DATASET INFORMATION\n")

for line in lines:

    if line.startswith("!Series_title"):
        print(line.strip())

    elif line.startswith("!Series_summary"):
        print(line.strip())

    elif line.startswith("!Sample_geo_accession"):
        print(line.strip())

    elif line.startswith("!Sample_title"):
        print(line.strip())

    elif line.startswith("!Sample_characteristics_ch1"):
        print(line.strip())
        # ==========================================
# STEP 4: EXTRACT SAMPLE METADATA
# ==========================================

import csv
import pandas as pd
import gzip
import os

file_path = os.path.join(
    "data",
    "GSE58135_series_matrix.txt.gz"
)

# Read GEO file
with gzip.open(file_path, "rt", encoding="utf-8") as file:
    lines = file.readlines()

# Store sample information
sample_data = {}

for line in lines:

    if line.startswith("!Sample_"):

        # Read tab-separated values while respecting quotation marks
        parts = next(csv.reader([line], delimiter="\t"))

        # Extract metadata field name
        key = parts[0].replace("!Sample_", "")

        # Extract values
        values = parts[1:]

        # Handle repeated metadata field names
        original_key = key
        count = 2

        while key in sample_data:
            key = f"{original_key}_{count}"
            count += 1

        sample_data[key] = values


# Find number of samples using GEO accession IDs
accession_key = "geo_accession"

if accession_key not in sample_data:
    raise ValueError("Sample accession IDs were not found.")

number_of_samples = len(sample_data[accession_key])

# Check metadata field lengths
valid_data = {}
invalid_fields = []

for key, values in sample_data.items():

    if len(values) == number_of_samples:
        valid_data[key] = values

    else:
        invalid_fields.append((key, len(values)))

# Convert into Pandas DataFrame
df = pd.DataFrame(valid_data)

# Display results
print("\nSAMPLE METADATA EXTRACTED SUCCESSFULLY!")

print("\nDataset dimensions:")
print(df.shape)

print("\nNumber of samples:")
print(number_of_samples)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst five samples:")
print(df.head())

print("\nFields with unexpected lengths:")
print(invalid_fields)
# ==========================================
# STEP 5: DATASET INSPECTION
# ==========================================

print("\nDATASET INFORMATION")

# Check rows and columns
print("\nDataset shape:")
print(df.shape)

# Check column data types
print("\nColumn data types:")
print(df.dtypes)

# Check basic information
print("\nDataset information:")
df.info()

# Check first five records
print("\nFirst five records:")
print(df.head())

# Check missing values
print("\nMissing values in each column:")
print(df.isnull().sum())

# Check duplicate sample IDs
print("\nDuplicate sample IDs:")
print(df["geo_accession"].duplicated().sum())
# ==========================================
# STEP 6: EXPORT EXTRACTED METADATA
# ==========================================

output_path = os.path.join(
    "results",
    "GSE58135_sample_metadata.csv"
)

df.to_csv(output_path, index=False)

print("\nMetadata exported successfully!")
print("Saved at:", output_path)
# ==========================================
# STEP 7: DATA CLEANING
# ==========================================

# Create a separate copy of original data
cleaned_df = df.copy()

print("\nBEFORE CLEANING")
print("Dataset shape:", cleaned_df.shape)


# 1. Remove unnecessary spaces from text columns

for column in cleaned_df.select_dtypes(include="object").columns:

    cleaned_df[column] = cleaned_df[column].apply(
        lambda x: x.strip() if isinstance(x, str) else x
    )


# 2. Convert empty strings into missing values

cleaned_df.replace(r"^\s*$", np.nan, regex=True, inplace=True)


# 3. Check duplicate sample identifiers

duplicate_count = cleaned_df["geo_accession"].duplicated().sum()

print("\nDuplicate sample IDs:", duplicate_count)


# 4. Check missing values after cleaning

print("\nMissing values after cleaning:")
print(cleaned_df.isnull().sum())


# 5. Check final dataset dimensions

print("\nAFTER CLEANING")
print("Dataset shape:", cleaned_df.shape)

print("\nCleaning completed successfully!")
# ==========================================
# STEP 9: EXPORT CLEANED DATA
# ==========================================

output_path = os.path.join(
    "results",
    "GSE58135_cleaned_metadata.csv"
)

cleaned_df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("File location:", output_path)
# ==========================================
# STEP 8: SAMPLE CHARACTERISTICS ANALYSIS
# ==========================================

print("\n================================")
print("SAMPLE CHARACTERISTICS ANALYSIS")
print("================================")

# Identify columns containing sample characteristics

characteristic_columns = [
    col for col in cleaned_df.columns
    if "characteristics" in col.lower()
]

print("\nCharacteristic columns found:")
print(characteristic_columns)


# Display values in each characteristic column

for column in characteristic_columns:

    print("\n--------------------------------")
    print("Column:", column)
    print("--------------------------------")

    print(
        cleaned_df[column].value_counts(dropna=False)
    )


# Display sample titles

if "title" in cleaned_df.columns:

    print("\nSample titles:")
    print(cleaned_df["title"].head(10))


print("\nSample characteristics analysis completed!")
# ==========================================
# STEP 9: EXPORT CLEANED DATA
# ==========================================

output_path = os.path.join(
    "results",
    "GSE58135_cleaned_metadata.csv"
)

cleaned_df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("File location:", output_path)
# ==========================================
# STEP 10: BASIC STATISTICAL ANALYSIS
# ==========================================

print("\n===== BASIC STATISTICAL ANALYSIS =====")

# Total number of samples
total_samples = len(cleaned_df)

print("\nTotal number of samples:", total_samples)

# Total metadata columns
total_columns = len(cleaned_df.columns)

print("Total metadata columns:", total_columns)

# Dataset dimensions
print("Dataset dimensions:", cleaned_df.shape)
# Sample source distribution

print("\n===== SAMPLE SOURCE DISTRIBUTION =====")

if "source_name_ch1" in cleaned_df.columns:

    source_counts = cleaned_df["source_name_ch1"].value_counts(
        dropna=False
    )

    print(source_counts)

else:
    print("Source name column not found.")
    # Sample characteristics summary

print("\n===== CHARACTERISTICS SUMMARY =====")

for column in characteristic_columns:

    print("\n", column)

    print(
        cleaned_df[column]
        .value_counts(dropna=False)
    )
    # Missing value percentage

print("\n===== MISSING VALUE PERCENTAGE =====")

missing_percentage = (
    cleaned_df.isnull().sum() /
    len(cleaned_df) * 100
)

print(missing_percentage.round(2))
# ==========================================
# STEP 11: DATA VISUALISATION
# ==========================================

if "source_name_ch1" in cleaned_df.columns:

    source_counts = (
        cleaned_df["source_name_ch1"]
        .value_counts()
    )

    plt.figure(figsize=(10, 6))

    source_counts.plot(
        kind="bar"
    )

    plt.title("Distribution of Biological Sample Sources")

    plt.xlabel("Sample Source")

    plt.ylabel("Number of Samples")

    plt.xticks(rotation=45, ha="right")

    plt.tight_layout()

    # Save graph
    plt.savefig(
        "results/Sample_Distribution.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

    print("\nGraph saved successfully!")

else:
    print("Sample source column not found.")
    # ==========================================
# STEP 12: FINAL STATISTICAL SUMMARY
# ==========================================

print("\n===== FINAL PROJECT SUMMARY =====")

summary = {
    "Total Samples": len(cleaned_df),
    "Total Metadata Columns": len(cleaned_df.columns),
    "Duplicate Sample IDs": cleaned_df["geo_accession"].duplicated().sum(),
    "Total Missing Values": cleaned_df.isnull().sum().sum()
}

summary_df = pd.DataFrame(
    list(summary.items()),
    columns=["Parameter", "Result"]
)

print(summary_df)

summary_df.to_csv(
    "results/Final_Statistical_Summary.csv",
    index=False
)

# Save sample distribution separately

source_counts = cleaned_df["source_name_ch1"].value_counts()

source_counts.to_csv(
    "results/Sample_Source_Distribution.csv",
    header=["Number_of_Samples"]
)

print("\nAll summary files saved successfully!")