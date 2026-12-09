SELECT 
  client,
  SUM(blocked) AS total_blocked
FROM rate_limits
WHERE endpoint = '/api/v1/auth'
GROUP BY client
QUALIFY DENSE_RANK() OVER (ORDER BY total_blocked DESC) <= 2
