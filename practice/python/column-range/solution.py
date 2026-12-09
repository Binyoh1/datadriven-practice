def min_and_max(nums: list) -> list:
  min_val = nums[0]
  max_val = nums[0]
  for i in range(len(nums)):
    if nums[i] < min_val:
      min_val = nums[i]
    if nums[i] > max_val:
      max_val = nums[i]
  
  return [min_val, max_val]
