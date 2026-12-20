def transfer_files(event_keys, source, dest):
  result = []
  seen = set()
  for key in event_keys:
    if key in seen:
       continue
    seen.add(key)
    if key not in source:
      continue
    if dest.get(key) == source[key]:
      continue
    result.append(key)
  
  return result
