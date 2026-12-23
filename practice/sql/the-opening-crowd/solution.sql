WITH launch_sessions AS (
  SELECT 
    ff.flag_id,
    COUNT(us.session_id) AS launch_window_sessions
  FROM feat_flags ff
  JOIN user_sessions us ON DATE(us.session_start) >= ff.created
    AND DATE(us.session_start) < ff.created + INTERVAL '30 days'
  GROUP BY 
    ff.flag_id
)
SELECT
  ff.flag_name,
  REPLACE(ff.flag_name, '_', ' ') AS display_name,
  ff.enabled,
  COALESCE(ls.launch_window_sessions, 0) AS launch_window_sessions
FROM feat_flags ff
LEFT JOIN launch_sessions ls ON ff.flag_id = ls.flag_id
ORDER BY ff.flag_name
