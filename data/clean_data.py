import pandas as pd

# Load survey data
file_path = "data/Dowry_or_Gifts_Survey_Responses - Form Responses 1 (1).csv"

df = pd.read_csv(file_path)
# Display basic information
print("Original data:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())
print("\nColumn names:")
print(df.columns.tolist())
df.columns = [
    "response_date",
    "marital_status",
    "age_group",
    "dowry_prevalence",
    "gifts_vs_dowry",
    "expensive_gift_expectations",
    "financial_pressure",
    "personal_experience",
    "reasons_for_dowry",
    "solutions",
    "additional_comments"
]

print("\nClean column names:")
print(df.columns.tolist())
df.to_csv("data/cleaned_survey_responses.csv", index=False)

print("\nCleaned dataset saved successfully!")