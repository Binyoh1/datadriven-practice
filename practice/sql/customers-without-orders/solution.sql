SELECT 
  COUNT(*) AS no_order_count
FROM users u
LEFT JOIN transactions t ON u.user_id = t.user_id
WHERE t.user_id IS NULL
