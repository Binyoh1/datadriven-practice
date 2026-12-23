WITH valid_messages AS (
  SELECT
    author,
    TRIM(message) AS message,
    CHAR_LENGTH(TRIM(message)) AS message_length,
    AVG(CHAR_LENGTH(TRIM(message))) OVER () AS avg_message_length
  FROM repo_commits
  WHERE NULLIF(TRIM(message), '') IS NOT NULL
)
SELECT 
  author,
  message,
  message_length
FROM valid_messages
WHERE message_length > avg_message_length
ORDER BY message_length DESC
