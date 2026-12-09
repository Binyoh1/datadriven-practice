def running_total(deposits: list[int]) -> list[int]:
  if not deposits:
    return []
  
  sums = []
  cum_sum = 0
  for val in deposits:
    cum_sum += val
    sums.append(cum_sum)
  
  return sums
