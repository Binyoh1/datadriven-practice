SELECT 
  transaction_date,
  user_id,
  COUNT(*) AS purchase_count
FROM (
  SELECT 
    user_id,
    transaction_date,
    MAX(transaction_date) OVER (PARTITION BY user_id) AS latest_transaction
  FROM transactions
)
WHERE transaction_date = latest_transaction
GROUP BY 
  user_id,
  transaction_date
ORDER BY transaction_date
