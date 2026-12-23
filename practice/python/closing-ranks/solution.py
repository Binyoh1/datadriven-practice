def merge_k_sorted(lists: list) -> list:
  output = []
  for l in lists:
    if l:
      output.extend(l)
  output.sort()
  return output
