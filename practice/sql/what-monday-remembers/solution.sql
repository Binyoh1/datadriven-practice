WITH weekday_sales AS (
  SELECT 
    product_category,
    sale_date,
    SUM(revenue) AS daily_revenue
  FROM store_sales_raw
  WHERE EXTRACT(ISODOW FROM sale_date) <= 5
  GROUP BY 
    product_category,
    sale_date
)
SELECT 
  product_category,
  sale_date,
  AVG(daily_revenue) OVER (
    PARTITION BY product_category
    ORDER BY sale_date
    RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW
  ) AS rolling_avg_revenue
FROM weekday_sales
