def unflatten(flat: dict) -> dict:
  unflattened = {}
  for key, val in flat.items():
    parts = key.split(".")
    current = unflattened
    for part in parts[:-1]:
      current = current.setdefault(part, {})
    current[parts[-1]] = val
  
  return unflattened
