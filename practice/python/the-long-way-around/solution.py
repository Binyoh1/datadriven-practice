def manual_sort(nums):
  new = nums[:]
  sorted_nums = []
  
  while len(nums) > 0:
    min_val = nums[0]
    min_idx = 0
    for i in range(1, len(nums)):
      if nums[i] < min_val:
        min_val = nums[i]
        min_idx = i
        
    sorted_nums += [min_val]
    nums = nums[:min_idx] + nums[min_idx+1:]  
  
  return sorted_nums
