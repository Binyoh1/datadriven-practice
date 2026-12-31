def is_rotation(pattern: str, other: str) -> bool:
  if len(pattern) != len(other):
    return False
    
  return other in (pattern + pattern)
