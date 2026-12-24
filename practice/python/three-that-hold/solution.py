def triangle_validator(lengths: list[int]):
  n = len(lengths)
  triplets = []
  for i in range(n):
    for j in range(i+1, n):
      for k in range(j+1, n):
        triplets.append([lengths[i], lengths[j], lengths[k]])
  
  count = 0
  for t in triplets:
    total = sum(t)
    if all([(total - val) > val for val in t]):
      count += 1
      
  return count
  
