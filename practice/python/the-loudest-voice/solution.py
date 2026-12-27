def majority_event_in_stream(events: list[str]):
  if not events:
    return None
  
  result = None
  counts = {}
  for event in events:
    counts[event] = counts.get(event, 0) + 1
  
  total = sum(counts.values())
  for event, count in counts.items():
    if count > (total / 2):
      result = event
      break
  
  return result
