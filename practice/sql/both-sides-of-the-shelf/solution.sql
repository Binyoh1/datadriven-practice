SELECT DISTINCT 
  at.owner_id,
  u.username
FROM users u
JOIN api_tokens at ON u.user_id = at.owner_id
WHERE at.scope IN ('read', 'write')
GROUP BY 
  at.owner_id,
  u.username
HAVING COUNT(DISTINCT at.scope) = 2
