def nth_highest_level(readings, n):
  dedup = list(set(readings))
  sorted_dedup = sorted(dedup, reverse=True)
  
  if len(sorted_dedup) < n:
    return None
  
  return sorted_dedup[n-1]
