def chunk_list(records, n):
  batches = [records[i:i+n] for i in range(0, len(records), n) if records]
  
  return batches
