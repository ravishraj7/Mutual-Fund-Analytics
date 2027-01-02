# Day 2 Data Cleaning Report

## Cleaning Summary

- Fund master: 40 rows saved to fund_master_cleaned.csv
- NAV history (0 invalid NAV rows removed): 46000 rows saved to nav_history_cleaned.csv
- AUM by fund house: 90 rows saved to aum_by_fund_house_cleaned.csv
- Monthly SIP inflows: 48 rows saved to monthly_sip_inflows_cleaned.csv
- Category inflows: 144 rows saved to category_inflows_cleaned.csv
- Industry folio count: 21 rows saved to industry_folio_count_cleaned.csv
- Scheme performance: 40 rows saved to scheme_performance_cleaned.csv
- Investor transactions (0 invalid rows removed): 32778 rows saved to investor_transactions_cleaned.csv
- Portfolio holdings: 322 rows saved to portfolio_holdings_cleaned.csv
- Benchmark indices: 8050 rows saved to benchmark_indices_cleaned.csv
- Live NAV data: 17298 rows saved to live_nav_data_cleaned.csv

## Cleaning Rules

- Dates converted to datetime where applicable.
- Numeric fields converted using errors='coerce'.
- Duplicate records removed using dataset-specific keys.
- Invalid NAV and transaction amounts removed.
- Expense ratios outside 0.1%–2.5% flagged.
- Unexpected transaction types and KYC statuses flagged.
- Original raw CSV files were not modified.
