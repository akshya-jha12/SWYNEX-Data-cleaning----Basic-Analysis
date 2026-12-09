# SWYNEX Internship – Task 2: Data Cleaning and Basic Analysis

## 1. Project Overview

This project was completed as part of the SWYNEX Bioinformatics Internship.

The objective was to perform data extraction, cleaning, basic statistical analysis and visualisation using a publicly available breast cancer dataset from the NCBI Gene Expression Omnibus (GEO).

## 2. Dataset Information

| Parameter | Details |
|---|---|
| Dataset title | Breast Cancer RNA-seq |
| GEO Accession | GSE58135 |
| Database | NCBI Gene Expression Omnibus (GEO) |
| Organism | Homo sapiens |
| Experiment type | Expression profiling by high-throughput sequencing |
| Total samples | 168 |

Dataset source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE58135

## 3. Tools and Technologies

- Python 3.14
- Spyder IDE
- Pandas
- NumPy
- Matplotlib
- Seaborn

## 4. Methodology

The following steps were performed:

1. Imported the downloaded GEO dataset and inspected its contents.
2. Extracted sample metadata.
3. Converted the metadata into a Pandas DataFrame.
4. Inspected dataset dimensions and data types.
5. Checked for missing values and duplicate sample identifiers.
6. Cleaned text fields and standardised empty values.
7. Performed basic statistical analysis.
8. Analysed biological sample-source distribution.
9. Generated a bar chart to visualise sample distribution.
10. Exported the cleaned metadata and statistical summaries.

## 5. Statistical Results

| Parameter | Result |
|---|---:|
| Total samples | 168 |
| Metadata columns | 40 |
| Duplicate sample IDs | 0 |
| Missing values | 0 |

## 6. Sample Distribution

| Sample category | Number of samples |
|---|---:|
| ER+ Breast Cancer Primary Tumour | 42 |
| Triple Negative Breast Cancer Primary Tumour | 42 |
| Uninvolved Breast Tissue Adjacent to ER+ Primary Tumour | 30 |
| Breast Cancer Cell Line | 28 |
| Uninvolved Breast Tissue Adjacent to TNBC Primary Tumour | 21 |
| Reduction Mammoplasty – No Known Cancer | 5 |

## 7. Visualisation

A bar chart was generated using Matplotlib to represent the distribution of biological sample sources.

The visualisation shows that ER-positive and triple-negative primary tumour groups are equally represented, while the reduction mammoplasty group has the fewest samples.

See `results/Sample_Distribution.png`.

## 8. Project Files

- `data/` – Downloaded dataset.
- `scripts/` – Python analysis script.
- `results/GSE58135_sample_metadata.csv` – Extracted sample metadata.
- `results/GSE58135_cleaned_metadata.csv` – Cleaned metadata.
- `results/Sample_Distribution.png` – Sample distribution graph.
- `results/Final_Statistical_Summary.csv` – Statistical summary.
- `results/Sample_Source_Distribution.csv` – Sample-source counts.

## 9. Conclusion

The GSE58135 dataset was successfully processed for sample metadata extraction, cleaning and basic statistical analysis.

A total of 168 samples and 40 metadata columns were examined. No duplicate sample identifiers or missing values were detected in the extracted metadata. Sample-source distribution was summarised and visualised using a bar chart.

This task provided practical experience in biological dataset handling, Python-based data cleaning, descriptive statistics and data visualisation.

## 10. Reference

Varley et al. (2014). Recurrent read-through fusion transcripts in breast cancer. Breast Cancer Research and Treatment, 146(2), 287–297.

GEO Accession: GSE58135