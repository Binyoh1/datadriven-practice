def prefix_sum(nums: list[int]) -> list[int]:
  balances = []
  cum_sum = 0
  for num in nums:
    cum_sum += num
    balances.append(cum_sum)

  return balances
