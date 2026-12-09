WITH user_transactions AS (
  SELECT
    user_id,
    total_amount,
    transaction_date,
    ROW_NUMBER() OVER (
      PARTITION BY user_id 
      ORDER BY transaction_date
    ) AS transaction_rank
  FROM transactions
)
  SELECT 
    user_id,
    total_amount,
    transaction_date
  FROM user_transactions
  WHERE transaction_rank = 2
