def sort_by_value(d: dict) -> list:
  pairs = [[k, v] for k, v in d.items()]
  pairs.sort(key=lambda k: (-k[1], k[0]))
  
  return pairs
