
# Mutual Fund Analytics – Data Dictionary

## 1. Project Overview

This project analyzes mutual fund data using Python, Pandas, SQLite and SQL.

The database follows a star-schema design with fund and date dimensions and multiple fact tables.

## 2. Database Tables

### A. dim_fund – Fund Dimension

| Column | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Unique AMFI scheme identifier; Primary Key |
| scheme_name | TEXT | Name of the mutual fund scheme |
| fund_house | TEXT | Asset management company |
| category | TEXT | Mutual fund category |
| sub_category | TEXT | Mutual fund subcategory |
| inception_date | TEXT | Scheme launch date |
| benchmark | TEXT | Benchmark index |
| expense_ratio_pct | REAL | Annual expense ratio in percentage |
| plan | TEXT | Direct or Regular plan |

Source: Fund master CSV.

### B. dim_date – Date Dimension

| Column | Data Type | Description |
|---|---|---|
| date_id | INTEGER | Unique date identifier; Primary Key |
| full_date | TEXT | Calendar date in YYYY-MM-DD format |
| year | INTEGER | Calendar year |
| month | INTEGER | Calendar month |
| day | INTEGER | Day of the month |
| quarter | INTEGER | Calendar quarter |

Source: NAV history CSV.

### C. fact_nav – NAV Fact

| Column | Data Type | Description |
|---|---|---|
| nav_id | INTEGER | Unique NAV record identifier; Primary Key |
| amfi_code | INTEGER | Fund identifier; Foreign Key |
| date_id | INTEGER | Date identifier; Foreign Key |
| nav | REAL | Net Asset Value per unit |

Source: Cleaned NAV history CSV.

### D. fact_transactions – Transaction Fact

| Column | Data Type | Description |
|---|---|---|
| transaction_id | INTEGER | Unique transaction identifier; Primary Key |
| investor_id | TEXT | Investor identifier |
| amfi_code | INTEGER | Fund identifier; Foreign Key |
| transaction_date | TEXT | Date of transaction |
| transaction_type | TEXT | SIP, Lumpsum or Redemption |
| amount_inr | REAL | Transaction amount in INR |
| state | TEXT | Investor state |
| payment_mode | TEXT | Transaction payment method |
| kyc_status | TEXT | Investor KYC status |

Source: Cleaned investor transactions CSV.

### E. fact_performance – Performance Fact

| Column | Data Type | Description |
|---|---|---|
| performance_id | INTEGER | Unique performance record; Primary Key |
| amfi_code | INTEGER | Fund identifier; Foreign Key |
| return_1yr_pct | REAL | One-year return percentage |
| return_3yr_pct | REAL | Three-year return percentage |
| return_5yr_pct | REAL | Five-year return percentage |
| alpha | REAL | Risk-adjusted excess return measure |
| beta | REAL | Market sensitivity measure |
| sharpe_ratio | REAL | Risk-adjusted return ratio |
| sortino_ratio | REAL | Downside-risk-adjusted return ratio |
| std_dev_ann_pct | REAL | Annualized standard deviation |
| max_drawdown_pct | REAL | Maximum peak-to-trough decline |

Source: Cleaned scheme performance CSV.

### F. fact_aum – Assets Under Management Fact

| Column | Data Type | Description |
|---|---|---|
| aum_id | INTEGER | Unique AUM record identifier; Primary Key |
| fund_house | TEXT | Asset management company |
| aum_crore | REAL | Assets under management in crore INR |

Source: AUM by fund house CSV.

## 3. Data Cleaning Rules

### NAV History
- Parsed dates into datetime format.
- Sorted by AMFI code and date.
- Removed duplicate fund-date records.
- Forward-filled missing NAV values within each scheme.
- Removed invalid NAV values (NAV <= 0).

### Investor Transactions
- Standardized transaction types.
- Converted transaction amounts to numeric.
- Removed invalid dates and amounts.
- Removed duplicate records.
- Standardized KYC status text.

### Scheme Performance
- Converted return and risk metrics into numeric values.
- Removed duplicate AMFI codes.
- Flagged expense ratios outside the 0.1%–2.5% range.

## 4. Primary and Foreign Keys

| Table | Key | Relationship |
|---|---|---|
| dim_fund | amfi_code | Primary Key |
| dim_date | date_id | Primary Key |
| fact_nav | nav_id | Primary Key |
| fact_nav | amfi_code | Foreign Key to dim_fund |
| fact_nav | date_id | Foreign Key to dim_date |
| fact_transactions | transaction_id | Primary Key |
| fact_transactions | amfi_code | Foreign Key to dim_fund |
| fact_performance | performance_id | Primary Key |
| fact_performance | amfi_code | Foreign Key to dim_fund |
| fact_aum | aum_id | Primary Key |

## 5. Data Sources

The project uses these raw datasets:

1. Fund master
2. NAV history
3. AUM by fund house
4. Monthly SIP inflows
5. Category inflows
6. Industry folio count
7. Scheme performance
8. Investor transactions
9. Portfolio holdings
10. Benchmark indices

Note: The above source list describes the project datasets. Only the datasets actually loaded into the six database tables are represented in the table definitions above.

## 6. Technology Stack

- Python
- Pandas
- SQLite
- SQLAlchemy
- SQL
- VS Code
- Git and GitHub

## 7. Project Deliverables

- Cleaned CSV datasets
- SQLite database
- SQL star schema
- Ten analytical SQL queries
- Data dictionary
- Data quality report
