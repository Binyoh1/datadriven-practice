def nth_highest_level(readings, n):
  dedup = []
  for r in readings:
    if r not in dedup:
      dedup.append(r)
  sorted_dedup = sorted(dedup, reverse=True)
  
  if len(sorted_dedup) < n:
    return None
  
  return sorted_dedup[n-1]
