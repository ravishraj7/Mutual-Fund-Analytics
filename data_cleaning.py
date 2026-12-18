
import pandas as pd
import glob
from pathlib import Path

# ==========================================
# PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

quality_report = []


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def find_file(pattern):
    files = glob.glob(str(RAW_DIR / pattern))

    if not files:
        raise FileNotFoundError(
            f"Required raw file not found: {pattern}"
        )

    return files[0]


def read_csv(pattern):
    file_path = find_file(pattern)

    df = pd.read_csv(file_path)
    df.columns = df.columns.str.strip().str.lower()

    print(f"\nReading: {Path(file_path).name}")

    return df


def clean_numeric(df, columns):
    for col in columns:
        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col], errors="coerce"
            )

    return df


def clean_date(df, columns):
    for col in columns:
        if col in df.columns:
            df[col] = pd.to_datetime(
                df[col], errors="coerce"
            )

    return df


def save_dataset(df, filename, description):
    output_path = PROCESSED_DIR / filename

    df.to_csv(output_path, index=False)

    quality_report.append(
        f"{description}: {len(df)} rows saved to {filename}"
    )

    print(f"Saved: {filename} ({len(df)} rows)")


# ==========================================
# 1. FUND MASTER
# ==========================================

funds = read_csv("*01_fund_master*.csv")

funds = clean_numeric(
    funds,
    [
        "amfi_code",
        "expense_ratio_pct",
        "exit_load_pct",
        "min_sip_amount",
        "min_lumpsum_amount"
    ]
)

funds = clean_date(funds, ["launch_date"])

funds = funds.dropna(subset=["amfi_code"])
funds["amfi_code"] = funds["amfi_code"].astype("int64")

funds = funds.drop_duplicates(
    subset=["amfi_code"], keep="last"
)

funds = funds[
    funds["expense_ratio_pct"].isna()
    | (funds["expense_ratio_pct"] >= 0)
]

save_dataset(
    funds,
    "fund_master_cleaned.csv",
    "Fund master"
)


# ==========================================
# 2. NAV HISTORY
# ==========================================

nav = read_csv("*02_nav_history*.csv")

nav = clean_numeric(
    nav,
    ["amfi_code", "nav"]
)

nav = clean_date(nav, ["date"])

nav = nav.dropna(
    subset=["amfi_code", "date"]
)

nav["amfi_code"] = nav["amfi_code"].astype("int64")

nav = nav.sort_values(
    ["amfi_code", "date"]
)

nav = nav.drop_duplicates(
    subset=["amfi_code", "date"],
    keep="last"
)

# Forward-fill missing NAV only within each scheme.
# This fills missing values in existing rows.
nav["nav"] = nav.groupby("amfi_code")["nav"].ffill()

invalid_nav = (
    nav["nav"].isna() | (nav["nav"] <= 0)
).sum()

nav = nav.dropna(subset=["nav"])
nav = nav[nav["nav"] > 0]

save_dataset(
    nav,
    "nav_history_cleaned.csv",
    f"NAV history ({invalid_nav} invalid NAV rows removed)"
)


# ==========================================
# 3. AUM BY FUND HOUSE
# ==========================================

aum = read_csv("*03_aum_by_fund_house*.csv")

aum = clean_date(aum, ["date"])

aum = clean_numeric(
    aum,
    [
        "aum_lakh_crore",
        "aum_crore",
        "num_schemes"
    ]
)

aum = aum.dropna(
    subset=["date", "fund_house"]
)

aum = aum.drop_duplicates(
    subset=["date", "fund_house"],
    keep="last"
)

aum = aum[
    (aum["aum_crore"].isna())
    | (aum["aum_crore"] >= 0)
]

save_dataset(
    aum,
    "aum_by_fund_house_cleaned.csv",
    "AUM by fund house"
)


# ==========================================
# 4. MONTHLY SIP INFLOWS
# ==========================================

sip = read_csv("*04_monthly_sip_inflows*.csv")

sip = clean_date(sip, ["month"])

sip = clean_numeric(
    sip,
    [
        "sip_inflow_crore",
        "active_sip_accounts_crore",
        "new_sip_accounts_lakh",
        "sip_aum_lakh_crore",
        "yoy_growth_pct"
    ]
)

sip = sip.dropna(subset=["month"])

sip = sip.drop_duplicates(
    subset=["month"],
    keep="last"
)

save_dataset(
    sip,
    "monthly_sip_inflows_cleaned.csv",
    "Monthly SIP inflows"
)


# ==========================================
# 5. CATEGORY INFLOWS
# ==========================================

category = read_csv("*05_category_inflows*.csv")

category = clean_date(category, ["month"])

category = clean_numeric(
    category,
    ["net_inflow_crore"]
)

category = category.dropna(
    subset=["month", "category"]
)

category = category.drop_duplicates(
    subset=["month", "category"],
    keep="last"
)

save_dataset(
    category,
    "category_inflows_cleaned.csv",
    "Category inflows"
)


# ==========================================
# 6. INDUSTRY FOLIO COUNT
# ==========================================

folios = read_csv("*06_industry_folio_count*.csv")

folios = clean_date(folios, ["month"])

folios = clean_numeric(
    folios,
    [
        "total_folios_crore",
        "equity_folios_crore",
        "debt_folios_crore",
        "hybrid_folios_crore",
        "others_folios_crore"
    ]
)

folios = folios.dropna(subset=["month"])

folios = folios.drop_duplicates(
    subset=["month"],
    keep="last"
)

save_dataset(
    folios,
    "industry_folio_count_cleaned.csv",
    "Industry folio count"
)


# ==========================================
# 7. SCHEME PERFORMANCE
# ==========================================

performance = read_csv("*07_scheme_performance*.csv")

performance = clean_numeric(
    performance,
    [
        "amfi_code",
        "return_1yr_pct",
        "return_3yr_pct",
        "return_5yr_pct",
        "benchmark_3yr_pct",
        "alpha",
        "beta",
        "sharpe_ratio",
        "sortino_ratio",
        "std_dev_ann_pct",
        "max_drawdown_pct",
        "aum_crore",
        "expense_ratio_pct",
        "morningstar_rating"
    ]
)

performance = performance.dropna(
    subset=["amfi_code"]
)

performance["amfi_code"] = (
    performance["amfi_code"].astype("int64")
)

performance = performance.drop_duplicates(
    subset=["amfi_code"],
    keep="last"
)

# Flag unusual expense ratios without deleting them.
performance["expense_ratio_anomaly"] = (
    ~performance["expense_ratio_pct"].between(
        0.1, 2.5, inclusive="both"
    )
)

# Flag unusually high or low return values for review.
for col in [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]:
    if col in performance.columns:
        performance[f"{col}_missing"] = (
            performance[col].isna()
        )

save_dataset(
    performance,
    "scheme_performance_cleaned.csv",
    "Scheme performance"
)


# ==========================================
# 8. INVESTOR TRANSACTIONS
# ==========================================

transactions = read_csv(
    "*08_investor_transactions*.csv"
)

transactions = clean_numeric(
    transactions,
    [
        "amfi_code",
        "amount_inr",
        "annual_income_lakh"
    ]
)

transactions = clean_date(
    transactions,
    ["transaction_date"]
)

transactions["transaction_type"] = (
    transactions["transaction_type"]
    .astype("string")
    .str.strip()
    .str.lower()
)

type_mapping = {
    "sip": "SIP",
    "lumpsum": "Lumpsum",
    "lump sum": "Lumpsum",
    "redemption": "Redemption"
}

transactions["transaction_type"] = (
    transactions["transaction_type"].replace(type_mapping)
)

transactions["kyc_status"] = (
    transactions["kyc_status"]
    .astype("string")
    .str.strip()
    .str.upper()
)

# Flag unexpected KYC values for review.
valid_kyc = ["VERIFIED", "PENDING", "REJECTED"]

transactions["kyc_status_valid"] = (
    transactions["kyc_status"].isin(valid_kyc)
)

# Flag unexpected transaction types.
valid_types = ["SIP", "Lumpsum", "Redemption"]

transactions["transaction_type_valid"] = (
    transactions["transaction_type"].isin(valid_types)
)

transactions = transactions.drop_duplicates()

invalid_transactions = (
    transactions["transaction_date"].isna()
    | transactions["amfi_code"].isna()
    | transactions["amount_inr"].isna()
    | (transactions["amount_inr"] <= 0)
)

removed_transactions = int(invalid_transactions.sum())

transactions = transactions.loc[
    ~invalid_transactions
].copy()

transactions["amfi_code"] = (
    transactions["amfi_code"].astype("int64")
)

save_dataset(
    transactions,
    "investor_transactions_cleaned.csv",
    f"Investor transactions ({removed_transactions} invalid rows removed)"
)


# ==========================================
# 9. PORTFOLIO HOLDINGS
# ==========================================

holdings = read_csv("*09_portfolio_holdings*.csv")

holdings = clean_numeric(
    holdings,
    [
        "amfi_code",
        "weight_pct",
        "market_value_cr",
        "current_price_inr"
    ]
)

holdings = clean_date(
    holdings,
    ["portfolio_date"]
)

holdings = holdings.dropna(
    subset=[
        "amfi_code",
        "stock_symbol",
        "portfolio_date"
    ]
)

holdings["amfi_code"] = (
    holdings["amfi_code"].astype("int64")
)

holdings = holdings.drop_duplicates(
    subset=[
        "amfi_code",
        "stock_symbol",
        "portfolio_date"
    ],
    keep="last"
)

holdings = holdings[
    (holdings["weight_pct"].isna())
    | (holdings["weight_pct"].between(0, 100))
]

holdings = holdings[
    (holdings["market_value_cr"].isna())
    | (holdings["market_value_cr"] >= 0)
]

save_dataset(
    holdings,
    "portfolio_holdings_cleaned.csv",
    "Portfolio holdings"
)


# ==========================================
# 10. BENCHMARK INDICES
# ==========================================

benchmark = read_csv("*10_benchmark_indices*.csv")

benchmark = clean_numeric(
    benchmark,
    ["close_value"]
)

benchmark = clean_date(
    benchmark,
    ["date"]
)

benchmark = benchmark.dropna(
    subset=["date", "index_name", "close_value"]
)

benchmark = benchmark[
    benchmark["close_value"] > 0
]

benchmark = benchmark.drop_duplicates(
    subset=["date", "index_name"],
    keep="last"
)

save_dataset(
    benchmark,
    "benchmark_indices_cleaned.csv",
    "Benchmark indices"
)


# ==========================================
# 11. LIVE NAV DATA (EXTRA DATASET)
# ==========================================

live_nav = read_csv("live_nav_data.csv")

live_nav = clean_numeric(
    live_nav,
    ["nav", "scheme_code"]
)

live_nav = clean_date(
    live_nav,
    ["date"]
)

live_nav = live_nav.dropna(
    subset=["date", "nav"]
)

live_nav = live_nav[
    live_nav["nav"] > 0
]

live_nav = live_nav.drop_duplicates(
    subset=["scheme_code", "date"],
    keep="last"
)

save_dataset(
    live_nav,
    "live_nav_data_cleaned.csv",
    "Live NAV data"
)


# ==========================================
# 12. DATA QUALITY REPORT
# ==========================================

report_path = REPORT_DIR / "data_quality_day2.md"

with open(report_path, "w", encoding="utf-8") as file:
    file.write("# Day 2 Data Cleaning Report\n\n")

    file.write("## Cleaning Summary\n\n")

    for item in quality_report:
        file.write(f"- {item}\n")

    file.write("\n## Cleaning Rules\n\n")
    file.write("- Dates converted to datetime where applicable.\n")
    file.write("- Numeric fields converted using errors='coerce'.\n")
    file.write("- Duplicate records removed using dataset-specific keys.\n")
    file.write("- Invalid NAV and transaction amounts removed.\n")
    file.write("- Expense ratios outside 0.1%–2.5% flagged.\n")
    file.write("- Unexpected transaction types and KYC statuses flagged.\n")
    file.write("- Original raw CSV files were not modified.\n")

print("\n====================================")
print("ALL DATA CLEANING COMPLETED!")
print("====================================")

for item in quality_report:
    print(item)

print("\nCleaned datasets saved in:")
print(PROCESSED_DIR)

print("\nQuality report saved in:")
print(report_path)
