def rotate_list(consumers: list, shift: int) -> list:
  if not shift or not consumers:
    return consumers
  
  rotations = shift % len(consumers)
    
  return consumers[-rotations:] + consumers[:-rotations]
