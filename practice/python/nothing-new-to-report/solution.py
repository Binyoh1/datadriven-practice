def the_gap_filler(values: list):
  result = []
  valid = None
  for val in values:
    if val is not None:
      valid = val
    result.append(valid)
      
  return result
  
