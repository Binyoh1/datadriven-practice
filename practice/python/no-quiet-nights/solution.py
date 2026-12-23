def group_by_hour(events):
  grouped = {}
  
  for event in events:
    hour_prefix = event["ts"][:13]
    if hour_prefix not in grouped:
      grouped[hour_prefix] = []
    grouped[hour_prefix].append(event["type"])
    
  return grouped
