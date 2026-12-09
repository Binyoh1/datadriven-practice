WITH format_ranking AS (
  SELECT
    ci.content_type,
    COUNT(ci.content_id) AS num_items,
    DENSE_RANK() OVER (ORDER BY COUNT(ci.content_id) DESC) AS type_rank
  FROM users u
  JOIN content_items ci ON u.user_id = ci.creator_id
  GROUP BY ci.content_type
),
valid_formats AS (
  SELECT
    content_type
  FROM format_ranking
  WHERE type_rank = 2
)
SELECT
  ci.*
FROM content_items ci
JOIN valid_formats v ON ci.content_type = v.content_type
