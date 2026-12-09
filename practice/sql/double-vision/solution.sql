SELECT 
  email,
  COUNT(user_id) AS occurrence_count,
  MIN(signup_date) AS earliest_signup,
  MAX(signup_date) AS latest_signup
FROM users
WHERE email IS NOT NULL
GROUP BY email
HAVING COUNT(user_id) > 1
ORDER BY occurrence_count DESC
