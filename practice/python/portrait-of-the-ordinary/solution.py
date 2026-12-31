def summarize_numbers(nums):
  if not nums:
    return {
    "mean": None,
    "median": None,
    "modes": []
  }
  
  sorted_nums = sorted(nums)
  n = len(nums)
  mid = n // 2
  counts = {}
  for num in nums:
    counts[num] = counts.get(num, 0) + 1
  max_count = max(counts.values())
  
  mean = sum(nums) / n
  if n % 2 == 1:
    median = float(sorted_nums[mid])
  else:
    median = (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
  modes = sorted([num for num, count in counts.items() if count == max_count])
  
  return {
    "mean": mean,
    "median": median,
    "modes": modes
  }
