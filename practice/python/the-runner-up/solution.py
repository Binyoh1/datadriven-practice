def the_runner_up(nums: list[int]):
  nums_sorted = sorted(set(nums))
  if len(nums_sorted) <= 1:
    return None
  return nums_sorted[-2]
