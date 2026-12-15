def cumulative_product(nums: list) -> list:
  cum_mul = 1
  result = []
  for num in nums:
    cum_mul *= num
    result.append(cum_mul)

  return result
