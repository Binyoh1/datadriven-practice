WITH engineering_senders AS (
  SELECT sender_id
  FROM chat_msgs
  WHERE channel = '#engineering'
),
data_team_senders AS (
  SELECT sender_id
  FROM chat_msgs
  WHERE channel = '#data-team'
)
SELECT DISTINCT
  e.sender_id
FROM engineering_senders e
JOIN data_team_senders d ON e.sender_id = d.sender_id
