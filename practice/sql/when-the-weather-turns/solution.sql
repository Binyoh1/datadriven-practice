WITH region_summary AS (
  SELECT 
    user_id AS region,
    SUM(CASE
      WHEN MONTH(transaction_date) BETWEEN 7 AND 9 THEN total_amount
    END) AS q3_sales,
    SUM(CASE
      WHEN MONTH(transaction_date) BETWEEN 10 AND 12 THEN total_amount
    END) AS q4_sales
  FROM transactions
  GROUP BY 
    region
  HAVING q3_sales IS NOT NULL
    AND q4_sales IS NOT NULL
)
SELECT
  region,
  TRUNC((q4_sales - q3_sales) * 100.0 / q3_sales) AS growth_pct
FROM region_summary
