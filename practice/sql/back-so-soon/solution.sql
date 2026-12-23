SELECT DISTINCT
  t1.user_id,
  t1.transaction_date
FROM transactions t1
JOIN transactions t2 ON t1.user_id = t2.user_id
  AND t1.transaction_date < t2.transaction_date
  AND t2.transaction_date BETWEEN t1.transaction_date + INTERVAL '1 day'
    AND t1.transaction_date + INTERVAL ' 7 days'
