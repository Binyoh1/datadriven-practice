def sort_by_value(d: dict) -> list:
  sorted_keys = sorted(d, key=lambda k: (-d[k], k))

  return [[k, d[k]] for k in sorted_keys]
