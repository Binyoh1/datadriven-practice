def count_key_occurrences(records, key):
  result = {}
  for r in records:
    if key in r:
      result[r[key]] = result.get(r[key], 0) + 1
  return result
