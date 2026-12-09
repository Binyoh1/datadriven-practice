def batch_with_metadata(records: list, n: int):
  count = 0
  batches = []
  for i in range(0, len(records), n):
    batches.append({
      "batch_index": count,
      "records": records[i:i+n],
      "is_last": i+n >= len(records)
    })
    count += 1
  
  return batches
