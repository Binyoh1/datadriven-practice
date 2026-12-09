SELECT
  TO_CHAR(us.session_start, 'yyyy-MM') AS month,
  COUNT(DISTINCT us.user_id) AS active_users,
  AVG(us.session_duration_sec) AS avg_duration_sec
FROM user_sessions us
WHERE session_start >= '2026-09-12' - INTERVAL '2 years'
GROUP BY TO_CHAR(us.session_start, 'yyyy-MM')
HAVING COUNT(*) > COUNT(DISTINCT us.user_id)
