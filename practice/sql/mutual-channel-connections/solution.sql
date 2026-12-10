SELECT DISTINCT 
  cm1.sender_id
FROM chat_msgs cm1
WHERE channel = '#engineering'
  AND EXISTS (
  SELECT 1
  FROM chat_msgs cm2
  WHERE cm1.sender_id = cm2.sender_id
    AND cm2.channel = '#data-team'
  
)
