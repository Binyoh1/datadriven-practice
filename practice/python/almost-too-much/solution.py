def count_under_limit(amounts, limit):
  total = 0
  count = 0
  for amount in sorted(amounts):
    if total + amount >= limit:
      break
    total += amount
    count += 1
  
  return count
