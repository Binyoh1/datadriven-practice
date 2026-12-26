SELECT 
  creator_id
FROM content_items
WHERE creator_id IS NOT NULL
GROUP BY creator_id
HAVING COUNT(content_id) >= 4
