SELECT 
  flag_name,
  owner,
  CASE WHEN enabled THEN 'Yes' ELSE 'No' END AS still_enabled,
  DATEDIFF('2026-05-01', created) / 365 AS years_since_creation
FROM feat_flags
WHERE created <= '2026-05-01' - INTERVAL '730 days'
ORDER BY
  flag_name,
  owner,
  still_enabled,
  years_since_creation
