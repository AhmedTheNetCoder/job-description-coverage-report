import pandas as pd

# === STEP 1: Load and merge raw datasets ===
# Reading dummy CSVs from a local data folder
role_df = pd.read_csv("./data/Role.csv")
family_df = pd.read_csv("./data/Family.csv")
job_profile_df = pd.read_csv("./data/Job Profile.csv")
job_profile_desc_df = pd.read_csv("./data/Job Profile-Long Descriptions.csv")

# Rename columns for consistency and clarity
role_df.rename(columns={
    'externalCode': 'Role_GUID',
    'name.en_GB': 'Role',
    'family.externalCode': 'Family_GUID'
}, inplace=True)

family_df.rename(columns={
    'externalCode': 'Family_GUID',
    'name.en_GB': 'Function'
}, inplace=True)

job_profile_df.rename(columns={
    'role.externalCode': 'Role_GUID',
    'externalCode': 'JobProfile_GUID'
}, inplace=True)

job_profile_desc_df.rename(columns={
    'externalCode': 'JobProfile_GUID',
    'longDesciptions.desc.defaultValue': 'Long Description'
}, inplace=True)

# Restrict Job Profile and Long Description DataFrames to required columns
job_profile_df = job_profile_df[['Role_GUID', 'JobProfile_GUID']]
job_profile_desc_df = job_profile_desc_df[['JobProfile_GUID', 'Long Description']]

# Merge datasets step-by-step
role_family = pd.merge(role_df, family_df, on='Family_GUID', how='left')
role_job = pd.merge(role_family, job_profile_df, on='Role_GUID', how='left')
final_output = pd.merge(role_job, job_profile_desc_df, on='JobProfile_GUID', how='left')

# Select desired columns and drop duplicates
final_output = final_output[['Role_GUID', 'Role', 'Function', 'Long Description']]
final_output.drop_duplicates(subset=['Role_GUID'], inplace=True)

# Remove rows where 'Function' is empty (either missing or blank)
final_output = final_output[final_output['Function'].notna() & (final_output['Function'].str.strip() != '')]

# === STEP 2: Analysis ===
total_roles = len(final_output)
print("Total number of unique roles:", total_roles)

# Create a boolean column: True if the Long Description is missing
final_output['Description Missing'] = final_output['Long Description'].apply(
    lambda x: pd.isna(x) or str(x).strip() == ""
)

# Group by 'Function' for analysis
missing_per_function = final_output.groupby('Function')['Description Missing'].sum()
total_per_function = final_output.groupby('Function').size()

# Construct detailed analysis DataFrame per function
analysis_df = pd.DataFrame({
    "Total_Roles": total_per_function,
    "Missing_Description": missing_per_function
})

# Overall summary metrics
total_missing_jd = analysis_df["Missing_Description"].sum()
jobs_with_jd = total_roles - total_missing_jd
jd_coverage = round((jobs_with_jd / total_roles) * 100)

# Add a summary row to the detailed analysis DataFrame
summary_row = pd.DataFrame({
    "Total_Roles": [total_roles],
    "Missing_Description": [total_missing_jd]
}, index=["TOTAL"])
analysis_df = pd.concat([analysis_df, summary_row])

# Create high-level summary table
summary_table = pd.DataFrame({
    "Attribute": [
        "Number of Unique JCP Roles",
        "Number of Jobs with Job Description",
        "JD Coverage"
    ],
    "Value": [
        total_roles,
        jobs_with_jd,
        f"{jd_coverage}%"
    ]
})

# === STEP 3: Export to Excel with multiple sheets ===
with pd.ExcelWriter("JD_Coverage_Report_Dummy.xlsx", engine='xlsxwriter') as writer:
    # Export full data without the 'Description Missing' column
    final_output.drop(columns=["Description Missing"]).to_excel(writer, sheet_name="Full Data", index=False)
    # Export breakdown analysis per function (detailed data)
    analysis_df.to_excel(writer, sheet_name="JD Breakdown", index=True)
    # Export high-level summary table
    summary_table.to_excel(writer, sheet_name="JD Summary", index=False)

print("Dummy JD Coverage Report generated successfully: JD_Coverage_Report_Dummy.xlsx")
