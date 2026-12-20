WITH live_tokens AS (
  SELECT 
    token_id,
    issued,
    expires
  FROM api_tokens
  WHERE issued < expires
    OR expires IS NULL
),
live_listings AS (
  SELECT
    issued AS event_date,
    1 AS is_live
  FROM live_tokens

  UNION ALL

  SELECT
    expires AS event_date,
    -1 AS is_live
  FROM live_tokens
  WHERE expires IS NOT NULL
),
daily_counts AS (
  SELECT 
    event_date,
    SUM(SUM(is_live)) OVER (
      ORDER BY event_date
      ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS live_count
  FROM live_listings
  GROUP BY event_date
),
peak_ranking AS (
  SELECT 
    lt.token_id,
    dc.event_date,
    dc.live_count,
    ROW_NUMBER() OVER (
      PARTITION BY lt.token_id
      ORDER BY dc.live_count DESC, dc.event_date
    ) AS peak_rank
  FROM live_tokens lt
  JOIN daily_counts dc ON lt.issued <= dc.event_date
    AND (lt.expires IS NULL OR lt.expires > dc.event_date)
)
SELECT 
  token_id,
  live_count AS peak_concurrent,
  event_date AS peak_date
FROM peak_ranking
WHERE peak_rank = 1
