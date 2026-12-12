SELECT 
  SUM(CASE 
    WHEN transaction_date >= '2026-09-17' - INTERVAL '30 days'
    THEN 1
  END) AS last_30,
  SUM(CASE
    WHEN transaction_date >= '2026-09-17' - INTERVAL '180days'
    THEN 1
  END) AS last_180,
  COUNT(transaction_id) AS all_time
FROM transactions
