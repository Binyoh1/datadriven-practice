def top_n_keys(data: dict, n: int) -> list:
  sorted_data = sorted(data, key=lambda k: (-data[k], k))
  
  return sorted_data[:n]
