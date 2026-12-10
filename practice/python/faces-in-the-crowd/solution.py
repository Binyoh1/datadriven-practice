def new_faces(daily_visitors: list[list]) -> list[int]:
  if not daily_visitors:
    return []
  
  seen = set()
  daily_sets = [set(day) for day in daily_visitors]
  daily_counts = []
  for day in daily_sets:
    if day <= seen:
      daily_counts.append(0)
    if not day <= seen:
      daily_counts.append(len(day - seen))
      seen.update(day - seen)  

  return daily_counts
