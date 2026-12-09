WITH valid_edge_locs AS (
  SELECT 
    edge_loc
  FROM cdn_logs
  WHERE cache_hit = 1
    AND req_path LIKE '%api%'
  GROUP BY edge_loc
  HAVING COUNT(*) > 0
)
SELECT 
  edge_loc,
  req_path,
  SUM(bytes) AS total_bytes
FROM cdn_logs
WHERE edge_loc IN (SELECT edge_loc FROM valid_edge_locs)
  AND req_path LIKE '%api%'
GROUP BY 
  edge_loc,
  req_path
ORDER BY total_bytes;
