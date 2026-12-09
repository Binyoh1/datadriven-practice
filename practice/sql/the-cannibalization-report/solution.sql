WITH valid_products AS (
  SELECT 
    p.product_id,
    p.product_name,
    p.category,
    MIN(t.transaction_date) AS first_sale
  FROM products p
  JOIN transactions t ON p.product_id = t.product_id
  GROUP BY 
    p.product_id,
    p.product_name,
    p.category
  HAVING MIN(t.transaction_date) >= (
    SELECT MAX(transaction_date) - INTERVAL '9 months'
    FROM transactions
  )
),
product_summary AS (
  SELECT 
    vp.product_name,
    vp.category,
    vp.first_sale,
    SUM(CASE 
      WHEN t.transaction_date >= vp.first_sale - INTERVAL '30 days'
      AND t.transaction_date < vp.first_sale
      THEN t.total_amount ELSE 0
    END) AS pre_entry_sales,
    SUM(CASE 
      WHEN transaction_date >= first_sale
      AND transaction_date < first_sale + INTERVAL '30 days' 
      THEN t.total_amount ELSE 0
    END) AS post_entry_sales
  FROM valid_products vp
  JOIN products p ON p.category = vp.category
  LEFT JOIN transactions t ON t.product_id = p.product_id
  GROUP BY 
    vp.product_name,
    vp.category,
    vp.first_sale
)
SELECT 
  product_name,
  category,
  pre_entry_sales,
  post_entry_sales,
  ROUND(
    ((post_entry_sales - pre_entry_sales) * 100.0)
    / COALESCE(NULLIF(pre_entry_sales, 0), post_entry_sales),
    2
  ) AS pct_change
FROM product_summary
