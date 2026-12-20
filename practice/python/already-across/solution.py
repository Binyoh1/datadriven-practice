def transfer_files(event_keys, source, dest):
  result = []
  for key in event_keys:
    if key in source and key not in dest:
      if key not in result:
        result.append(key)
    elif key in source and source[key] != dest[key]:
      if key not in result:
        result.append(key)
  
  return result
