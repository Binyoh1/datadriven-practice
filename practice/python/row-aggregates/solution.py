def row_sums(matrix: list[list]) -> list:
  result = []
  for row in matrix:
    total = 0
    for val in row:
      total += val
    result.append(total)
    
  return result
