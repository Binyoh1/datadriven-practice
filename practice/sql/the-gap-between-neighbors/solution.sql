SELECT 
  s1.svc_name AS svc1,
  AVG(ABS(s1.latency - s2.latency)) AS latency_diff
FROM svc_health s1
JOIN svc_health s2 ON s1.check_id <> s2.check_id
  AND s1.region = s2.region
  AND s1.status = 'healthy'
  AND s2.status = 'healthy'
  AND ABS(s1.uptime - s2.uptime) <= 5.0
GROUP BY svc1
