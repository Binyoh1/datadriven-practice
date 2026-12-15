def second_largest_no_builtins(nums: list[int]) -> int:
  sorted_nums = []
  while len(nums) > 0:
    min_val = nums[0]
    min_idx = 0
    for i in range(1, len(nums)):
      if nums[i] < min_val:
        min_val = nums[i]
        min_idx = i
    if min_val not in sorted_nums:
      sorted_nums += [min_val]
    nums = nums[:min_idx] + nums[min_idx+1:]

  return sorted_nums[-2]
