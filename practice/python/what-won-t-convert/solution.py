def cast_to_int(values: list) -> list:
  result = []
  for v in values:
    if v == None:
      result.append(None)
    elif isinstance(v, str):
      if v.strip("-").isdigit():
        result.append(int(v))
      else: result.append(None)
    else:
      result.append(int(v))
      
  return result
