def detect_outliers(values: list, k: float) -> list:
  mean = sum(values) / len(values)
  result = []
  for i, val in enumerate(values):
    if val > k * mean:
      result.append(i)

  return result
