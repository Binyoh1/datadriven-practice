def majority_element(nums: list[int]) -> int:
  n = len(nums)
  result = None
  for num in nums:
    if nums.count(num) > n//2:
      result = num
      break

  return result
