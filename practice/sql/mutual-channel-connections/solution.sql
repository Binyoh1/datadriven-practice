SELECT DISTINCT 
  sender_id
FROM chat_msgs
WHERE sender_id IN (
  SELECT sender_id
  FROM chat_msgs
  WHERE channel = '#engineering'
)
  AND sender_id IN (
    SELECT sender_id
    FROM chat_msgs
    WHERE channel = '#data-team'
  )
