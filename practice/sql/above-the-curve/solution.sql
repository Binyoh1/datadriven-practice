WITH user_spend AS (
  SELECT
    user_id,
    SUM(total_amount) AS total
  FROM transactions
  GROUP BY user_id
),
avg_user_spend AS (
  SELECT 
    user_id,
    total,
    total - AVG(total) OVER() AS above_avg
  FROM user_spend
)
SELECT 
  user_id,
  total,
  above_avg
FROM avg_user_spend
WHERE above_avg > 0
ORDER BY total DESC;
