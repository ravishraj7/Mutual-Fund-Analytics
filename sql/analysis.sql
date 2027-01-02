
-- ==========================================
-- MUTUAL FUND ANALYTICS
-- DAY 2: 10 ANALYTICAL SQL QUERIES
-- ==========================================

-- 1. Top 5 fund houses by AUM
-- Note: Current schema stores AUM by fund house, not individual scheme.
SELECT
    fund_house,
    aum_crore
FROM fact_aum
ORDER BY aum_crore DESC
LIMIT 5;


-- 2. Average NAV per month
SELECT
    d.year,
    d.month,
    ROUND(AVG(n.nav), 4) AS average_nav
FROM fact_nav n
JOIN dim_date d ON n.date_id = d.date_id
GROUP BY d.year, d.month
ORDER BY d.year, d.month;


-- 3. SIP year-over-year growth
WITH yearly_sip AS (
    SELECT
        CAST(strftime('%Y', transaction_date) AS INTEGER) AS year,
        SUM(amount_inr) AS total_sip
    FROM fact_transactions
    WHERE UPPER(transaction_type) = 'SIP'
    GROUP BY year
)
SELECT
    year,
    ROUND(total_sip, 2) AS total_sip,
    ROUND(
        (total_sip - LAG(total_sip) OVER (ORDER BY year))
        * 100.0 /
        NULLIF(LAG(total_sip) OVER (ORDER BY year), 0),
        2
    ) AS yoy_growth_pct
FROM yearly_sip
ORDER BY year;


-- 4. Transactions by state
SELECT
    state,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;


-- 5. Funds with expense ratio below 1%
SELECT
    amfi_code,
    scheme_name,
    fund_house,
    expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct ASC;


-- 6. Number of funds by category
SELECT
    category,
    COUNT(*) AS total_funds
FROM dim_fund
GROUP BY category
ORDER BY total_funds DESC;


-- 7. Transaction summary by transaction type
SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount,
    ROUND(AVG(amount_inr), 2) AS average_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount DESC;


-- 8. Top 10 funds by 1-year return
SELECT
    f.amfi_code,
    f.scheme_name,
    p.return_1yr_pct
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
WHERE p.return_1yr_pct IS NOT NULL
ORDER BY p.return_1yr_pct DESC
LIMIT 10;


-- 9. Monthly transaction amount
SELECT
    strftime('%Y-%m', transaction_date) AS transaction_month,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS monthly_amount
FROM fact_transactions
GROUP BY transaction_month
ORDER BY transaction_month;


-- 10. Top 10 funds by Sharpe ratio
SELECT
    f.amfi_code,
    f.scheme_name,
    p.sharpe_ratio
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
WHERE p.sharpe_ratio IS NOT NULL
ORDER BY p.sharpe_ratio DESC
LIMIT 10;
