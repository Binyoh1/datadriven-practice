def odd_positions(items):
  result = []
  for idx, item in enumerate(items):
    if idx % 2 == 1:
      result.append(item)
  
  return result
