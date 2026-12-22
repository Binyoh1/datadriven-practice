SELECT 
  age_bucket,
  COUNT(user_id) AS user_count
FROM users
WHERE account_status = 'pending_verification'
  AND YEAR(signup_date) = 2025
GROUP BY age_bucket
HAVING COUNT(user_id) > 4
