SELECT 
  *
FROM api_tokens
WHERE issued IS NOT NULL
  AND last_used IS NOT NULL
