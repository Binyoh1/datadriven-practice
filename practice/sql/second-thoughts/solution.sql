WITH daily AS (
SELECT
    CAST(sent_at AS DATE) AS send_date,
    (
      SUM(CASE WHEN edited = TRUE THEN 1 ELSE 0 END)
      / COUNT(msg_id) * 1.0
    ) AS pct_edited
  FROM chat_msgs
  GROUP BY send_date
)
SELECT
  cm.*
FROM chat_msgs cm
JOIN daily d ON CAST(cm.sent_at AS DATE) = d.send_date
  AND d.pct_edited > 0.5
