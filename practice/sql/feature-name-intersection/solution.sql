SELECT 
  feat_name,
  SUM(CASE WHEN source = 'user_sessions' THEN 1 END) AS session_rows,
  SUM(CASE WHEN source = 'page_views' THEN 1 END) AS page_rows,
  MAX(CASE WHEN source = 'user_sessions' THEN updated END) AS last_seen_session,
  MAX(CASE WHEN source = 'page_views' THEN updated END) AS last_seen_page
FROM ml_features
WHERE avg_val IS NOT NULL
  AND feat_name IN (
    SELECT feat_name
    FROM ml_features
    WHERE source = 'user_sessions'
  )
  AND feat_name IN (
    SELECT feat_name
    FROM ml_features
    WHERE source = 'page_views'
  )
GROUP BY feat_name
ORDER BY feat_name
