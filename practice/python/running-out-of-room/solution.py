def size_by_extension(entries: list[str]) -> dict[str, int]:
  result = {}
  for entry in entries:
    parts = entry.split(" ")
    splits = parts[0].split("/")
    if "." not in splits[-1]:
      file_type = "no_ext"
    else:
      file_type = splits[-1].split(".")[-1]
    val = int(parts[-1])
    result[file_type.lower()] = result.get(file_type.lower(), 0) + val
    
  return result
  
