def max_avg_subarray(nums, k):
  if k > len(nums):
    return None
  
  groups = []
  for i in range(len(nums)):
    group = nums[i:i+k]
    if len(group) == k:
      groups.append(group)
      
  return max([sum(group) / len(group) for group in groups])
  
