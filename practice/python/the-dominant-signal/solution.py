def most_frequent(items: list) -> list:
  counts = {}
  result = []
  for item in items:
    counts[item] = counts.get(item, 0) + 1
   
  for item, count in counts.items():
    if count == max(counts.values()):
      result.append(item)
  
  return sorted(result)
