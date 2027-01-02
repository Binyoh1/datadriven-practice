def count_under_limit(amounts, limit):
  total = 0
  count = 0
  for amount in sorted(amounts):
    if total + amount < limit:
      total += amount
      count += 1
    else:
      break
  
  return count
