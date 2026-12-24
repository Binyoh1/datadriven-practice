def flat_map_one_level(items: list) -> list[int]:
  result = []
  for item in items:
    if isinstance(item, list):
      result.extend(item)
    else:
      result.append(item)

  return result
