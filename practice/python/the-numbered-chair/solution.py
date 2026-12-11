def nth_highest_key(n: int, data: dict[str, int]) -> str:
  if len(data) < n-1:
    return None
  
  sorted_data = sorted(data, key=lambda k: (-data[k], k))
  return sorted_data[n-1]
  
