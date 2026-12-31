def is_rotation(pattern: str, other: str) -> bool:
  if pattern == other:
    return True
  is_rotation = False
  for i in range(len(pattern)):
    if (pattern[i:] + pattern[:i]) == other:
      is_rotation = True
      break
  
  return is_rotation
