def cyclic_sort(nums: list) -> list:
  i = 0
  n = len(nums)
  while i < n:
    valid_idx = nums[i] - 1
    if nums[i] != nums[valid_idx]:
      nums[i], nums[valid_idx] = nums[valid_idx], nums[i]
    else:
      i += 1

  return nums
