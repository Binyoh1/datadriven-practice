WITH non_transacting AS (
  SELECT 
    us.user_id
  FROM user_sessions us
  LEFT JOIN transactions t ON us.user_id = t.user_id
  GROUP BY us.user_id
  HAVING COALESCE(COUNT(transaction_id), 0) = 0
)
SELECT 
  TO_CHAR(us.session_start, 'yyyy-MM') AS session_month,
  COUNT(DISTINCT nt.user_id) AS non_converting_users
FROM user_sessions us
JOIN non_transacting nt ON us.user_id = nt.user_id
  AND us.device_id IS NOT NULL
GROUP BY session_month
ORDER BY 
  non_converting_users DESC,
  session_month
LIMIT 1
