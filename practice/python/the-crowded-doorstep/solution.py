def top_destination(shipments):
  if not shipments or not any([v for v in shipments.values()]):
    return None
  
  counts = {}
  for warehouse, cities in shipments.items():
    if not cities:
      continue
    for city in cities:
      counts[city] = counts.get(city, 0) + 1
      
  sorted_counts = sorted(counts, key=lambda k: (-counts[k], k))
  
  return sorted_counts[0]
