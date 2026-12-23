SELECT
  u.user_id,
  u.username,
  u.email,
  a.call_id,
  a.endpoint
FROM users u
INNER JOIN api_calls a
  ON u.user_id = a.user_id
WHERE a.endpoint LIKE '%auth%';
