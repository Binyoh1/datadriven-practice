SELECT
  i.content_type,
  COUNT(v.view_id) AS view_count
FROM content_views v
JOIN content_items i ON v.content_id = i.content_id
GROUP BY i.content_type;
