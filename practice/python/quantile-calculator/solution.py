def quantile_calculator(data: list[float], percentile: float):
  sorted_data = sorted(data)
  idx = percentile / 100 * (len(data) - 1)
  lower_idx, upper_idx = int(idx), -(int(-idx // 1))
  if lower_idx == upper_idx:
    return float(sorted_data[lower_idx])
  
  lower_val = sorted_data[lower_idx]
  upper_val = sorted_data[upper_idx]
  result = lower_val + (idx - lower_idx) * (upper_val - lower_val)
  return result
  
