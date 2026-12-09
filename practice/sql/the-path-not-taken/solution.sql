WITH new_firsts AS (
  SELECT 
    user_id,
    MIN(viewed_at) AS first_new_view
  FROM page_views
  WHERE page_url = 'new_editor'
  GROUP BY user_id
)
SELECT DISTINCT 
  nf.user_id
FROM new_firsts nf
WHERE NOT EXISTS (
  SELECT 1
  FROM page_views pv
  WHERE pv.user_id = nf.user_id
    AND pv.page_url = 'classic_editor'
    AND pv.viewed_at < nf.first_new_view
)
