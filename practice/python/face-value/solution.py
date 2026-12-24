def cast_to_int(values: list) -> list:
  result = []
  for v in values:
    try:
      result.append(int(v))
    except (ValueError, TypeError):
      result.append(None)
  
  return result
