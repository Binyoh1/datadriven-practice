def transpose(grid: list) -> list[list]:
  if not grid or not grid[0]:
    return []
  
  transposed = []
  num_vals = len(grid[0]) - 1
  while num_vals >= 0:
    vals = []
    for val in grid:
      vals.append(val[num_vals])
    transposed.append(vals)
    num_vals -= 1
  transposed.reverse()
  
  return transposed
