SELECT 
  TO_CHAR(transaction_date, 'yyyy-MM') AS month,
  SUM(total_amount) AS monthly_revenue,
  FLOOR(AVG(SUM(total_amount)) OVER (
    ORDER BY TO_CHAR(transaction_date, 'yyyy-MM')
    ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
  )) AS cumulative_avg
FROM transactions
WHERE EXTRACT(YEAR FROM transaction_date) = 2026
GROUP BY TO_CHAR(transaction_date, 'yyyy-MM')
ORDER BY month
