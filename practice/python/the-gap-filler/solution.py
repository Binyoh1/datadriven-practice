def the_gap_filler(values: list):
  if not values:
    return []
  
  valid = values[0]
  result = [valid]
  for val in values[1:]:
    if val == None:
      result.append(valid)
    else:
      result.append(val)
      valid = val
      
  return result
  
