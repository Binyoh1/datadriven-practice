def deduplicate(records: list[dict], key: str):
  seen = set()
  cleaned = []
  for r in records:
    if key not in r:
      cleaned.append(r)
      continue
    if r[key] not in seen and key in r:
      cleaned.append(r)
      seen.add(r[key])
      
  return cleaned
  
