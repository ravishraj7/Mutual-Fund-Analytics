
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, event, text

# ==========================================
# PATHS AND DATABASE CONNECTION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "bluestock_mf.db"
DATA_DIR = BASE_DIR / "data" / "processed"

engine = create_engine(f"sqlite:///{DB_PATH}")


@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys = ON")
    cursor.close()


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def load_csv(filename):
    path = DATA_DIR / filename

    if not path.exists():
        raise FileNotFoundError(f"Missing cleaned file: {path}")

    df = pd.read_csv(path)
    df.columns = df.columns.str.strip().str.lower()

    print(f"Reading {filename}: {len(df)} rows")
    return df


def save_table(df, table_name, connection):
    df.to_sql(
        table_name,
        con=connection,
        if_exists="append",
        index=False
    )

    print(f"{table_name}: {len(df)} rows loaded")


def format_date(df, column):
    if column in df.columns:
        df[column] = pd.to_datetime(
            df[column], errors="coerce"
        ).dt.strftime("%Y-%m-%d")

    return df


# ==========================================
# LOAD ALL DATA
# ==========================================

try:
    with engine.begin() as conn:

        # ----------------------------------
        # 1. CLEAR OLD DATA
        # ----------------------------------

        tables = [
            "fact_live_nav",
            "fact_benchmark_indices",
            "fact_portfolio_holdings",
            "fact_industry_folios",
            "fact_category_inflows",
            "fact_monthly_sip",
            "fact_aum",
            "fact_performance",
            "fact_transactions",
            "fact_nav",
            "dim_date",
            "dim_fund"
        ]

        for table in tables:
            conn.execute(text(f'DELETE FROM "{table}"'))

        # ----------------------------------
        # 2. FUND MASTER
        # ----------------------------------

        funds = load_csv("fund_master_cleaned.csv")

        funds = funds.rename(
            columns={"launch_date": "inception_date"}
        )

        funds = format_date(funds, "inception_date")

        fund_columns = [
            "amfi_code",
            "fund_house",
            "scheme_name",
            "category",
            "sub_category",
            "plan",
            "inception_date",
            "benchmark",
            "expense_ratio_pct",
            "exit_load_pct",
            "min_sip_amount",
            "min_lumpsum_amount",
            "fund_manager",
            "risk_category",
            "sebi_category_code"
        ]

        funds = funds[fund_columns].drop_duplicates(
            subset=["amfi_code"]
        )

        funds["amfi_code"] = funds["amfi_code"].astype(int)

        save_table(funds, "dim_fund", conn)

        # ----------------------------------
        # 3. NAV HISTORY AND DATE DIMENSION
        # ----------------------------------

        nav = load_csv("nav_history_cleaned.csv")

        nav["date"] = pd.to_datetime(
            nav["date"], errors="coerce"
        )

        nav = nav.dropna(
            subset=["amfi_code", "date", "nav"]
        )

        nav["amfi_code"] = nav["amfi_code"].astype(int)

        nav["full_date"] = nav["date"].dt.strftime("%Y-%m-%d")

        dates = nav[["full_date"]].drop_duplicates().copy()

        dates["year"] = pd.to_datetime(
            dates["full_date"]
        ).dt.year

        dates["month"] = pd.to_datetime(
            dates["full_date"]
        ).dt.month

        dates["day"] = pd.to_datetime(
            dates["full_date"]
        ).dt.day

        dates["quarter"] = pd.to_datetime(
            dates["full_date"]
        ).dt.quarter

        save_table(dates, "dim_date", conn)

        date_lookup = pd.read_sql(
            text("SELECT date_id, full_date FROM dim_date"),
            conn
        )

        nav = nav.merge(
            date_lookup,
            on="full_date",
            how="inner"
        )

        nav_fact = nav[
            ["amfi_code", "date_id", "nav"]
        ].drop_duplicates(
            subset=["amfi_code", "date_id"]
        )

        save_table(nav_fact, "fact_nav", conn)

        # ----------------------------------
        # 4. INVESTOR TRANSACTIONS
        # ----------------------------------

        transactions = load_csv(
            "investor_transactions_cleaned.csv"
        )

        transactions = format_date(
            transactions, "transaction_date"
        )

        transaction_columns = [
            "investor_id",
            "amfi_code",
            "transaction_date",
            "transaction_type",
            "amount_inr",
            "state",
            "city",
            "city_tier",
            "age_group",
            "gender",
            "annual_income_lakh",
            "payment_mode",
            "kyc_status"
        ]

        transactions = transactions[
            transaction_columns
        ].dropna(
            subset=["amfi_code", "transaction_date", "amount_inr"]
        )

        transactions["amfi_code"] = (
            transactions["amfi_code"].astype(int)
        )

        valid_funds = set(funds["amfi_code"])

        transactions = transactions[
            transactions["amfi_code"].isin(valid_funds)
        ]

        save_table(
            transactions,
            "fact_transactions",
            conn
        )

        # ----------------------------------
        # 5. SCHEME PERFORMANCE
        # ----------------------------------

        performance = load_csv(
            "scheme_performance_cleaned.csv"
        )

        performance_columns = [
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
            "morningstar_rating",
            "risk_grade"
        ]

        performance = performance[
            performance_columns
        ].dropna(subset=["amfi_code"])

        performance["amfi_code"] = (
            performance["amfi_code"].astype(int)
        )

        performance = performance[
            performance["amfi_code"].isin(valid_funds)
        ]

        save_table(
            performance,
            "fact_performance",
            conn
        )

        # ----------------------------------
        # 6. AUM BY FUND HOUSE
        # ----------------------------------

        aum = load_csv(
            "aum_by_fund_house_cleaned.csv"
        )

        aum = format_date(aum, "date")

        aum = aum[
            [
                "date",
                "fund_house",
                "aum_lakh_crore",
                "aum_crore",
                "num_schemes"
            ]
        ]

        save_table(aum, "fact_aum", conn)

        # ----------------------------------
        # 7. MONTHLY SIP INFLOWS
        # ----------------------------------

        sip = load_csv(
            "monthly_sip_inflows_cleaned.csv"
        )

        sip = format_date(sip, "month")

        save_table(
            sip[
                [
                    "month",
                    "sip_inflow_crore",
                    "active_sip_accounts_crore",
                    "new_sip_accounts_lakh",
                    "sip_aum_lakh_crore",
                    "yoy_growth_pct"
                ]
            ],
            "fact_monthly_sip",
            conn
        )

        # ----------------------------------
        # 8. CATEGORY INFLOWS
        # ----------------------------------

        category = load_csv(
            "category_inflows_cleaned.csv"
        )

        category = format_date(category, "month")

        save_table(
            category[
                ["month", "category", "net_inflow_crore"]
            ],
            "fact_category_inflows",
            conn
        )

        # ----------------------------------
        # 9. INDUSTRY FOLIO COUNT
        # ----------------------------------

        folios = load_csv(
            "industry_folio_count_cleaned.csv"
        )

        folios = format_date(folios, "month")

        save_table(
            folios[
                [
                    "month",
                    "total_folios_crore",
                    "equity_folios_crore",
                    "debt_folios_crore",
                    "hybrid_folios_crore",
                    "others_folios_crore"
                ]
            ],
            "fact_industry_folios",
            conn
        )

        # ----------------------------------
        # 10. PORTFOLIO HOLDINGS
        # ----------------------------------

        holdings = load_csv(
            "portfolio_holdings_cleaned.csv"
        )

        holdings = format_date(
            holdings, "portfolio_date"
        )

        holdings["amfi_code"] = (
            holdings["amfi_code"].astype(int)
        )

        holdings = holdings[
            holdings["amfi_code"].isin(valid_funds)
        ]

        save_table(
            holdings[
                [
                    "amfi_code",
                    "stock_symbol",
                    "stock_name",
                    "sector",
                    "weight_pct",
                    "market_value_cr",
                    "current_price_inr",
                    "portfolio_date"
                ]
            ],
            "fact_portfolio_holdings",
            conn
        )

        # ----------------------------------
        # 11. BENCHMARK INDICES
        # ----------------------------------

        benchmark = load_csv(
            "benchmark_indices_cleaned.csv"
        )

        benchmark = format_date(benchmark, "date")

        save_table(
            benchmark[
                ["date", "index_name", "close_value"]
            ],
            "fact_benchmark_indices",
            conn
        )

        # ----------------------------------
        # 12. LIVE NAV
        # ----------------------------------

        live_nav = load_csv(
            "live_nav_data_cleaned.csv"
        )

        live_nav = format_date(live_nav, "date")

        live_nav["scheme_code"] = (
            live_nav["scheme_code"].astype("string")
        )

        save_table(
            live_nav[
                ["date", "nav", "scheme_code", "scheme_name"]
            ],
            "fact_live_nav",
            conn
        )

        # ----------------------------------
        # 13. VERIFY FOREIGN KEYS
        # ----------------------------------

        violations = conn.execute(
            text("PRAGMA foreign_key_check")
        ).fetchall()

        if violations:
            raise ValueError(
                f"Foreign key violations: {violations}"
            )

        print("\nForeign key check passed!")

    # ----------------------------------
    # 14. VERIFY ROW COUNTS
    # ----------------------------------

    print("\nDATABASE LOADING COMPLETED!")

    with engine.connect() as conn:

        for table in [
            "dim_fund",
            "dim_date",
            "fact_nav",
            "fact_transactions",
            "fact_performance",
            "fact_aum",
            "fact_monthly_sip",
            "fact_category_inflows",
            "fact_industry_folios",
            "fact_portfolio_holdings",
            "fact_benchmark_indices",
            "fact_live_nav"
        ]:

            count = conn.execute(
                text(f'SELECT COUNT(*) FROM "{table}"')
            ).scalar_one()

            print(f"{table}: {count} rows")

except Exception as error:
    print("\nDATABASE LOADING FAILED!")
    print("Error:", repr(error))
    raise

finally:
    engine.dispose()
