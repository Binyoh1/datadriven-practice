def remove_consecutive_dupes(items):
  if not items:
    return []
  current_val = items[0]
  result = [current_val]
  for val in items[1:]:
    if val != current_val:
      result.append(val)
      current_val = val
  
  return result
