def filter_integers(items: list) -> list[int]:
  int_items = []
  for item in items:
    if isinstance(item, int) and not isinstance(item, bool):
      int_items.append(item)
  return int_items
