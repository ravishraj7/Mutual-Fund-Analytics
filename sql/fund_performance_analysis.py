
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project folders
DATA_PATH = Path("data/processed/scheme_performance_cleaned.csv")
REPORT_DIR = Path("reports")
REPORT_DIR.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

print("FUND PERFORMANCE ANALYSIS")
print("=" * 50)

# Basic information
print("\nTotal funds:", len(df))
print("\nAvailable columns:")
print(df.columns.tolist())

# Convert performance columns to numeric
numeric_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "expense_ratio_pct"
]

for col in numeric_columns:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Top 10 funds by 3-year returns
top_10 = df.dropna(subset=["return_3yr_pct"]).nlargest(
    10, "return_3yr_pct"
)

print("\nTOP 10 FUNDS BY 3-YEAR RETURNS")
print(top_10[["scheme_name", "return_3yr_pct"]].to_string(index=False))

top_10.to_csv(REPORT_DIR / "top_10_funds.csv", index=False)

# Average returns
print("\nAVERAGE FUND RETURNS")
for col in ["return_1yr_pct", "return_3yr_pct", "return_5yr_pct"]:
    if col in df.columns:
        print(f"{col}: {df[col].mean():.2f}%")

# Top funds by Sharpe ratio
if "sharpe_ratio" in df.columns:
    top_sharpe = df.dropna(subset=["sharpe_ratio"]).nlargest(
        10, "sharpe_ratio"
    )
    top_sharpe.to_csv(
        REPORT_DIR / "top_10_sharpe_funds.csv", index=False
    )

# Create 3-year return chart
plt.figure(figsize=(12, 6))
plt.barh(top_10["scheme_name"], top_10["return_3yr_pct"])
plt.xlabel("3-Year Return (%)")
plt.ylabel("Mutual Fund")
plt.title("Top 10 Mutual Funds by 3-Year Returns")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(REPORT_DIR / "top_10_fund_returns.png")
plt.close()

print("\nAnalysis completed successfully!")
print("Reports saved in:", REPORT_DIR)
