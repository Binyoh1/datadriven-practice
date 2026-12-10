def new_faces(daily_visitors: list[list]) -> list[int]:
  seen = set()
  daily_counts = []
  for day in daily_visitors:
    daily_counts.append(len(set(day) - seen)) 
    seen.update(day)

  return daily_counts
