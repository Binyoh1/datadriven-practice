WITH sender_channels AS (
  SELECT DISTINCT
    sender_id,
    channel
  FROM chat_msgs
),
connections AS (
  SELECT DISTINCT
    sc1.sender_id AS user_id,
    sc2.sender_id AS connected_id
  FROM sender_channels sc1
  CROSS JOIN sender_channels sc2 ON sc1.channel = sc2.channel
    AND sc1.sender_id <> sc2.sender_id
),
user_views AS (
  SELECT DISTINCT
    user_id,
    page_url
  FROM page_views
),
connection_views AS (
  SELECT 
    c.user_id,
    c.connected_id,
    uv.page_url
  FROM connections c
  JOIN user_views uv ON c.connected_id = uv.user_id
    AND c.user_id <> uv.user_id
)
SELECT
  cv.user_id,
  cv.page_url
FROM connection_views cv
LEFT JOIN user_views uv ON cv.user_id = uv.user_id
  AND cv.page_url = uv.page_url
WHERE uv.page_url IS NULL
GROUP BY 
  cv.user_id,
  cv.page_url
HAVING COUNT(DISTINCT cv.connected_id) >= 2
