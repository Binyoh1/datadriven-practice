def extract_diagonal(cells: list, size: int) -> list:
  return [cells[(i * size) + i] for i in range(size)]
