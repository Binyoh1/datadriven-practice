WITH revenue_months AS (
  SELECT DISTINCT 
    TO_CHAR(transaction_date, 'yyyy-MM') AS calendar_month,
    YEAR(transaction_date) AS revenue_year,
    MONTH(transaction_date) AS revenue_month
  FROM transactions
),
users AS (
  SELECT 
    user_id,
    TO_CHAR(MIN(transaction_date), 'yyyy-MM') AS first_month,
    TO_CHAR(MAX(transaction_date), 'yyyy-MM') AS last_month
  FROM transactions
  GROUP BY user_id
),
user_monthly AS (
  SELECT 
    u.user_id,
    rm.revenue_year,
    rm.revenue_month,
    COALESCE(SUM(t.total_amount), 0) AS revenue,
    COALESCE(
      LAG(SUM(t.total_amount), 1) OVER (
        PARTITION BY u.user_id
        ORDER BY rm.revenue_year, rm.revenue_month
      ),
      0
    ) AS prev_revenue
  FROM users u
  CROSS JOIN revenue_months rm
  LEFT JOIN transactions t
    ON u.user_id = t.user_id
    AND rm.revenue_year = YEAR(t.transaction_date)
    AND rm.revenue_month = MONTH(t.transaction_date)
  WHERE rm.calendar_month BETWEEN u.first_month AND u.last_month
  GROUP BY 
    u.user_id,
    rm.revenue_year,
    rm.revenue_month
)
SELECT 
 user_id,
 revenue_year,
 revenue_month,
 revenue,
 revenue - prev_revenue AS revenue_change
FROM user_monthly
WHERE revenue <> 0
