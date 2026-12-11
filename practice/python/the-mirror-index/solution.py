def invert_dict(d: dict) -> dict:
  values = []
  for val in d.values():
    if str(val) not in values:
      values.append(str(val))
  result = {}
  for val in values:
    if val not in result:
      result[val] = []
    for k, v in d.items():
      if str(v) == val:
        result[val].append(k)
      result[val] = sorted(result[val])
      
  return result
  
