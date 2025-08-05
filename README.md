# Job Description Coverage Report

This project analyzes job description coverage across organizational roles using data exported from SAP SuccessFactors.  
It was originally developed during my Eidaad training program at PDO.  
**Note:** All data in this repository is dummy and does not contain confidential information.

## Features
- Imports role, family, and job profile data.
- Flags roles without job descriptions.
- Calculates coverage percentage.
- Generates an Excel report with:
  - Full dataset
  - Function-level breakdown
  - High-level summary

## Pipeline
1. Export Job Profile Report from SuccessFactors (ZIP format).
2. Extract relevant CSV files (`Role.csv`, `Family.csv`, `Job Profile.csv`, `Job Profile-Long Descriptions.csv`).
3. Clean and merge data using Python (Pandas).
4. Analyze coverage and flag missing descriptions.
5. Export structured results to Excel.

## Example Output
- `JD_Coverage_Report.xlsx`
  - **Full Data:** Complete list of roles and descriptions.
  - **JD Breakdown:** Analysis per business function.
  - **JD Summary:** High-level coverage metrics.

## Tools Used
- Python (Pandas, XlsxWriter)
- Microsoft Excel
- (Optional) Power BI for advanced visualization

## Disclaimer
This repository uses **dummy data** to demonstrate the logic and workflow.  
The original project was implemented in a confidential HR setting at PDO.
