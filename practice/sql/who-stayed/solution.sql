WITH user_active_months AS (
  SELECT DISTINCT
    user_id,
    DATE_PART('month', session_start) AS month_num
  FROM user_sessions
  WHERE session_start BETWEEN '2026-01-01' AND '2026-06-30'
),
month_ranking AS (
  SELECT
    user_id,
    month_num,
    month_num - ROW_NUMBER() OVER (
      PARTITION BY user_id
      ORDER BY month_num
    ) AS month_seq
  FROM user_active_months
),
user_streaks AS (
  SELECT
    user_id,
    month_seq,
    COUNT(*) as streak
  FROM month_ranking
  GROUP BY 
    user_id,
    month_seq
)
SELECT
  user_id,
  MAX(streak) AS streak_length,
  DENSE_RANK() OVER (ORDER BY MAX(streak) DESC) AS standing
FROM user_streaks
GROUP BY user_id
ORDER BY 
  streak_length DESC,
  user_id
