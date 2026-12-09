def index_of_all(readings: list[int], target: int) -> list[int]:
  positions = []
  for idx, val in enumerate(readings):
    if val == target:
      positions.append(idx)


  return positions
