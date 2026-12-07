# Author: Madie Baker
# ISM2411 Capstone - Accounting Analysis

import pandas as pd

# 1. LOAD
df = pd.read_csv("data/capstone_accounting.csv")

print(df.shape)
print(df.head())
df.info()
print(df.isnull().sum())
print(df.describe())
print(df["Expense Category"].value_counts())
print(df["Department"].value_counts())
print("Duplicate rows:", df.duplicated().sum())
# 2. CLEAN

# Standardize column names for easier analysis
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Remove duplicate rows to prevent double counting invoices
df = df.drop_duplicates()

# Standardize expense category capitalization and spacing
df["expense_category"] = df["expense_category"].str.strip().str.title()

print(df["expense_category"].value_counts())
print("Shape after removing duplicates:", df.shape)
# Correct misspellings so expenses are grouped correctly
df["expense_category"] = df["expense_category"].replace({
    "Office Suplies": "Office Supplies",
    "Sofware": "Software"
})

# Convert invoice amounts from text to numbers
df["amount"] = df["amount"].str.replace("$", "", regex=False)
df["amount"] = df["amount"].str.replace(",", "", regex=False)
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

# Convert invoice dates and identify invalid dates
df["invoice_date"] = pd.to_datetime(
    df["invoice_date"], format="mixed", errors="coerce"
)

print(df["expense_category"].value_counts())
print(df.isnull().sum())
print(df.describe())
print("Negative amounts:", (df["amount"] < 0).sum())
# Remove invalid dates because they cannot be used for time analysis
df = df.dropna(subset=["invoice_date"])

# Label missing departments as Unknown to preserve invoice amounts
df["department"] = df["department"].fillna("Unknown")

# Replace impossible payment durations with missing values
df["days_to_pay"] = df["days_to_pay"].replace(9999, float("nan"))

print("Clean shape:", df.shape)
print(df.isnull().sum())
print(df.describe())
# 3. DERIVED COLUMNS

df["month"] = df["invoice_date"].dt.month
df["quarter"] = df["invoice_date"].dt.quarter

# 4. DESCRIPTIVE SUMMARY

print("\nDescriptive statistics:")
print(df.describe().to_string())
# 5. BUSINESS QUESTION 1
# Which department has the highest total net expenses?

import matplotlib.pyplot as plt

# Retain negative amounts because they represent credit memos
department_expenses = df.groupby("department")["amount"].sum().sort_values(ascending=False)

print("\nNet expenses by department:")
print(department_expenses)

department_expenses.plot(kind="bar", color="steelblue")

plt.title("Total Net Expenses by Department")
plt.xlabel("Department")
plt.ylabel("Net Expenses ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/department_expenses.png", dpi=150, bbox_inches="tight")
plt.show()
# 6. BUSINESS QUESTION 2
# Which expense category accounts for the most spending?

category_expenses = df.groupby("expense_category")["amount"].sum().sort_values(ascending=False)

print("\nNet expenses by category:")
print(category_expenses)

plt.figure(figsize=(10, 6))
category_expenses.plot(kind="bar", color="seagreen")

plt.title("Total Net Expenses by Category")
plt.xlabel("Expense Category")
plt.ylabel("Net Expenses ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/category_expenses.png", dpi=150, bbox_inches="tight")
plt.show()
# 7. BUSINESS QUESTION 3
# Which month has the highest total net expenses?

monthly_expenses = df.groupby("month")["amount"].sum()

print("\nNet expenses by month:")
print(monthly_expenses)

plt.figure(figsize=(10, 6))
monthly_expenses.plot(kind="line", marker="o", color="darkorange")

plt.title("Monthly Net Expenses in 2025")
plt.xlabel("Month")
plt.ylabel("Net Expenses ($)")
plt.xticks(range(1, 13))
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("charts/monthly_expenses.png", dpi=150, bbox_inches="tight")
plt.show()

# 8. SAVE CLEAN DATA
df.to_csv("data/clean_data.csv", index=False)
print("Capstone complete. Clean data saved.")