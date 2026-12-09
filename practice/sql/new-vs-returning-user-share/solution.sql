WITH first_events AS (
  SELECT
    user_id,
    MIN(STRFTIME('%Y-%m', event_timestamp)) AS first_month
  FROM event_data
  WHERE user_id IS NOT NULL
  GROUP BY user_id
),
active_months AS (
  SELECT DISTINCT 
    STRFTIME('%Y-%m', ed.event_timestamp) AS month,
    ed.user_id,
    fe.first_month
  FROM event_data ed
  INNER JOIN first_events fe ON ed.user_id = fe.user_id
    AND ed.user_id IS NOT NULL
  ORDER BY month
),
monthly_users AS (
  SELECT 
    month,
    COUNT(user_id) AS total_users,
    SUM(CASE WHEN first_month = month THEN 1 ELSE 0 END) AS new_users
  FROM active_months
  GROUP BY month
)
SELECT
  month,
  new_users * 1.0 / total_users AS new_user_ratio,
  1.0 - (new_users * 1.0 / total_users) AS returning_user_ratio
FROM monthly_users
