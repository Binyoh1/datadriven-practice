def the_version_parade(versions: list[str]):
  pairings = {}
  for v in versions:
    if v not in pairings:
      pairings[v] = []
    parts = v.split(".")
    pairings[v].extend([int(p) for p in parts])
  return sorted(versions, key=pairings.get)
  
