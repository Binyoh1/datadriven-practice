SELECT 
  topic,
  COUNT(msg_id) AS msg_count
FROM stream_msgs
GROUP BY topic
HAVING COUNT(msg_id) < 6
