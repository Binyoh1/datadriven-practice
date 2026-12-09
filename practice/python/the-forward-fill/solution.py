def forward_fill(values: list) -> list:
  result = []
  current = None
  for val in values:
    if val:
      current = val
    result.append(current)
    
  return result
  
