SELECT
  p.category,
  COALESCE(
    CAST(
      SUM(CASE WHEN in_stock = 1 THEN t.total_amount END) * 100 
      / SUM(t.total_amount)
      AS INTEGER
    ),
    0
  ) AS in_stock_revenue_pct
FROM products p
JOIN transactions t ON p.product_id = t.product_id
GROUP BY p.category
ORDER BY
  in_stock_revenue_pct DESC,
  p.category
