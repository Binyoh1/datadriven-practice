def count_key_occurrences(records, key):
  result = {}
  for record in records:
    if key in record:
      result[record[key]] = result.get(record[key], 0) + 1
  return result
