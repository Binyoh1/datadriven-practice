WITH read_owners AS (
  SELECT 
    owner_id
  FROM api_tokens
  WHERE scope = 'read'
),
write_owners AS (
  SELECT 
    owner_id
  FROM api_tokens
  WHERE scope = 'write'
)
SELECT DISTINCT 
  r.owner_id,
  u.username
FROM read_owners r
JOIN write_owners w ON r.owner_id = w.owner_id
JOIN users u ON r.owner_id = u.user_id
ORDER BY r.owner_id
