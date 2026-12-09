def is_power_of_two(n: int) -> bool:
  if n <= 0:
    return False
  is_power = (n & (n-1)) == 0

  return is_power
