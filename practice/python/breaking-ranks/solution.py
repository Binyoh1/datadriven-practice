def transpose_matrix(matrix: list) -> list:
  return [list(col) for col in zip(*matrix)]
