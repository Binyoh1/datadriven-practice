def align_columns(left: list[int], right: list[int]):
  output = []
  l = None
  r = None  
  if left and right:
    for l, r in zip(left, right):
      output.append([l, r])
  
  diff = len(left) - len(right)
  if diff > 0:
    for l in left[-diff:]:
      output.append([l, r])
  if diff < 0:
    for r in right[diff:]:
      output.append([l, r])

  return output
