SELECT 
  TO_CHAR(us.session_start, 'yyyy-MM') AS session_month,
  COUNT(DISTINCT us.user_id) AS non_converting_users
FROM user_sessions us
WHERE us.device_id IS NOT NULL
  AND NOT EXISTS (
    SELECT 1
    FROM transactions t
    WHERE t.user_id = us.user_id
  )
GROUP BY session_month
ORDER BY 
  non_converting_users DESC,
  session_month
LIMIT 1
