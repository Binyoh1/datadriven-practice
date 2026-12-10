def top_n_keys(data: dict, n: int) -> list:
  sorted_data = sorted(data, key=data.get, reverse=True)
  
  return sorted_data[:n]
