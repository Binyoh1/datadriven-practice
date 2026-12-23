SELECT 
  i.content_type,
  AVG(v.watch_seconds) AS avg_watch_time
FROM content_views v
JOIN content_items i ON v.content_id = i.content_id
GROUP BY i.content_type
ORDER BY i.content_type;
