WITH cum_product_totals AS (
  SELECT
    product_id,
    TO_CHAR(CAST(transaction_date AS DATE), 'YYYY-MM') AS "month",
    total_amount,
    SUM(total_amount) OVER (
      PARTITION BY product_id 
      ORDER BY DATE_TRUNC('month', CAST(transaction_date AS DATE))
      ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS cumulative_total
  FROM transactions
  WHERE product_id IS NOT NULL
)
SELECT
  product_id,
  month,
  SUM(total_amount) AS monthly_total,
  cumulative_total
FROM cum_product_totals
GROUP BY 
  product_id,
  month,
  cumulative_total
