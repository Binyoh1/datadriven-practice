def size_by_extension(entries: list[str]) -> dict[str, int]:
  result = {}
  for entry in entries:
    parts = entry.split(" ")
    splits = parts[0].split("/")
    if "." not in splits[-1]:
      ext = "no_ext"
    else:
      ext = splits[-1].rsplit(".")[-1]
    val = int(parts[-1])
    result[ext.lower()] = result.get(ext.lower(), 0) + val
    
  return result
  
