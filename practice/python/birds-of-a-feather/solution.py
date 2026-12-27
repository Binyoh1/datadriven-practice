def partition_by(records, key):
  result = {}
  for record in records:
    if key in record:
      result[record[key]] = result.get(record[key], []) + [record]

  return result
