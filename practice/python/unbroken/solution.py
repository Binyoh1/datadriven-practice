def longest_hold(readings):
  if not readings:
    return 0
  count = 0
  counts = []
  for i in range(len(readings)):
    if readings[i] >= readings[i-1]:
      count += 1
    if (not readings[i] >= readings[i-1] )or (i == max(range(len(readings)))):
      counts.append(count)
      count = 1

  return max(counts)
