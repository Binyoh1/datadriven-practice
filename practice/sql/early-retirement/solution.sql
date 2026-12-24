WITH feature_summary AS (
SELECT 
  feat_name,
  SUM(CASE WHEN source = 'user_sessions' THEN 1 END) AS session_rows,
  SUM(CASE WHEN source = 'page_views' THEN 1 END) AS page_rows,
  MAX(CASE WHEN source = 'user_sessions' THEN updated END) AS last_seen_session,
  MAX(CASE WHEN source = 'page_views' THEN updated END) AS last_seen_page
FROM ml_features
WHERE avg_val IS NOT NULL
GROUP BY feat_name
)
SELECT 
  feat_name,
  session_rows,
  page_rows,
  last_seen_session,
  last_seen_page
FROM feature_summary
WHERE session_rows > 0
  AND page_rows > 0
ORDER BY feat_name
