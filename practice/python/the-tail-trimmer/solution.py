def remove_kth_from_end(lst: list, k: int) -> list:
  if k > len(lst):
    return lst
  output = lst.copy()
  output.pop(len(lst) - k)
  
  return output
