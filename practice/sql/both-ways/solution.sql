SELECT 
  transaction_date,
  SUM(total_amount) AS net_revenue
FROM transactions
WHERE (
  transaction_date BETWEEN '2026-04-01' AND '2026-06-30'
  AND total_amount > 0
)
  OR total_amount < 0
GROUP BY transaction_date
ORDER BY transaction_date
