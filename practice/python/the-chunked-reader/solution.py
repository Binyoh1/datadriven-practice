def chunked_read(lines: list, chunk_size: int):
  batches = []
  for i in range(0, len(lines), chunk_size):
    batches.append(lines[i:i+chunk_size])
  return batches
