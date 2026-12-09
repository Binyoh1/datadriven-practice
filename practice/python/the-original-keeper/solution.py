def dedup_preserve_order(items: list) -> list:
  new_items = []
  for item in items:
    if item not in new_items:
      new_items.append(item)
  return new_items
  
