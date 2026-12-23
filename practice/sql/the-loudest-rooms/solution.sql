SELECT
  cm.channel,
  COUNT(ai.impression_id) AS impression_count
FROM chat_msgs cm
JOIN ad_impressions ai ON cm.sender_id = ai.user_id
GROUP BY cm.channel
ORDER BY impression_count DESC
