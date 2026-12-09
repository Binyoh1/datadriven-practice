def dictionary_key_intersection(d1: dict, d2: dict) -> list[list]:
  reconciled = []
  for key, val in d1.items():
    if key in d2:
      reconciled.append([key, val])
      
  return sorted(reconciled)
  
