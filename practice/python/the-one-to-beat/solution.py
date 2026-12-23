def running_peak(nums: list[int]) -> list[int]:
  if not nums:
    return []
  
  peak= nums[0]
  output = []
  for num in nums:
    if num > peak:
      peak = num
    output.append(peak)

  return output
