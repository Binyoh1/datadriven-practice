WITH scope_dates AS (
  SELECT
    scope,
    MIN(issued) AS earliest,
    MAX(issued) AS latest,
    MAX(issued) - MIN(issued) AS day_spread
  FROM api_tokens
  WHERE expires IS NULL
  GROUP BY scope
)
SELECT
  sd.scope,
  sd.day_spread,
  COUNT(CASE WHEN at.issued = sd.earliest THEN at.token_id END) AS tokens_at_earliest,
  COUNT(CASE WHEN at.issued = sd.latest THEN at.token_id END) AS tokens_at_latest
FROM scope_dates sd
JOIN api_tokens at ON sd.scope = at.scope
GROUP BY
  sd.scope,
  sd.day_spread
ORDER BY day_spread DESC
