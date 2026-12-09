SELECT 
  *,
  ROW_NUMBER() OVER (
    PARTITION BY server_name, message
    ORDER BY log_timestamp
  ) AS log_rank,
  MAX(CAST(log_timestamp AS TIMESTAMP)) OVER () AS newest_entry
FROM server_logs
QUALIFY log_rank = 1
  AND CAST(log_timestamp AS TIMESTAMP) >= newest_entry - INTERVAL '90 days'
