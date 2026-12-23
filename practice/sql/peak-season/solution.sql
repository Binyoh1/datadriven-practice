WITH profit_ranking AS (
  SELECT 
    o.region,
    MONTH(t.transaction_date) AS txn_month,
    SUM(o.profit) AS total_profit,
    RANK() OVER (ORDER BY SUM(o.profit) DESC) AS profit_rank
  FROM orders o
  JOIN transactions t ON MOD(o.order_id, 100) = MOD(t.transaction_id, 100)
  GROUP BY 
    o.region,
    MONTH(t.transaction_date)
)
SELECT 
  region,
  txn_month,
  total_profit
FROM profit_ranking
WHERE profit_rank = 1
