SELECT 
  u.username
FROM users u
WHERE EXISTS (
  SELECT 1
  FROM transactions t
  WHERE u.user_id = t.user_id
)
  AND EXISTS (
    SELECT 1
    FROM user_sessions s
    WHERE u.user_id = s.user_id
  )
ORDER BY u.username
