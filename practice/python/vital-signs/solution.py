def final_health(initial_health, changes):
  result = initial_health
  for c in changes:
    result += c
    if result < 0:
      result = 0
      continue
    if result > 100:
      result = 100
      continue
  
  return result
