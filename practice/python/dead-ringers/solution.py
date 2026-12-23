def count_occur(items: list, target) -> int:
  count = 0
  for item in items:
    if item == target:
      count += 1

  return count
