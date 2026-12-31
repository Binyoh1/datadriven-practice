SELECT 
  region,
  LOWER(SPLIT_PART(hostname, '-', 1)) AS role,
  COUNT(DISTINCT hostname) AS hostname_count
FROM infra_nodes
GROUP BY 
  region,
  role
HAVING COUNT(DISTINCT SPLIT_PART(hostname, '-', 1)) > 1
