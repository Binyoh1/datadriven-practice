def hourly_event_counts(logs: list[tuple[str, str]]) -> dict[str, dict[str, int]]:
  buckets = {}
  for timestamp, event in logs:
    hour = timestamp[:13]
    if hour not in buckets:
      buckets[hour] = {}
    if event not in buckets[hour]:
      buckets[hour][event] = 0
    buckets[hour][event] += 1
  
  return buckets
  
