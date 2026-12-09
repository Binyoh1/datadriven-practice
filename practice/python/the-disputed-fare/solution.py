def find_fare_pair(fares, target):
  diffs = {}
  for idx, fare in enumerate(fares):
    diff = target - fare
    if diff in diffs:
      return [diffs[diff], idx]
    if fare not in diffs:
      diffs[fare] = idx
  
  return None
