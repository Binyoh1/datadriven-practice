def count_nulls(values:list) -> int:
  count = 0
  for val in values:
    if val is None:
      count += 1
  
  return count
