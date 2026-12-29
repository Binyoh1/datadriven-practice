def highest_common_factor(first, second):
  smaller = min([first, second])
  larger = max([first, second])
  while smaller != 0:
    larger, smaller = smaller, larger % smaller
    
  return abs(larger)
