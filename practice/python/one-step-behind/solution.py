def lag(values: list) -> list:
  result = []
  for i in range(len(values)):
    if i == 0:
      result.append(None)
    else:
      result.append(values[i-1])
  
  return result
