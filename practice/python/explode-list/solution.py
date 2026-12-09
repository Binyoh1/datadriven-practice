def flatten(nested: list) -> list:
  flattened = []
  for item in nested:
    if isinstance(item, list):
      flattened.extend(item)
    else:
      flattened.append(item)

  return flattened
