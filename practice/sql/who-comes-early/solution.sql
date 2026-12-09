SELECT 
  EXTRACT(YEAR FROM signup_date) AS signup_year,
  COUNT(user_id) * 1.0 / 7 AS avg_monthly_signups
FROM users
WHERE EXTRACT(MONTH FROM signup_date) BETWEEN 1 AND 7
GROUP BY signup_year
ORDER BY signup_year
