WITH user_sessions AS (
  SELECT 
    feat_name,
    COUNT(feat_id) AS session_rows,
    MAX(updated) AS last_seen_session
  FROM ml_features
  WHERE avg_val IS NOT NULL
    AND source = 'user_sessions'
  GROUP BY feat_name
),
page_views AS (
  SELECT 
    feat_name,
    COUNT(feat_id) AS page_rows,
    MAX(updated) AS last_seen_page
  FROM ml_features
  WHERE avg_val IS NOT NULL
    AND source = 'page_views'
  GROUP BY feat_name
)
SELECT 
  us.feat_name,
  us.session_rows,
  pv.page_rows,
  us.last_seen_session,
  pv.last_seen_page
FROM user_sessions us
JOIN page_views pv ON us.feat_name = pv.feat_name
ORDER BY us.feat_name
