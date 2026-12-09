def find_missing_ranges(nums: list, lower: int, upper: int) -> list:
  result = []
  expected = lower
  
  for num in nums:
   if num < expected:
     continue
   
   if num > expected:
     start = expected
     end = num - 1
     result.append([start, end])
   expected = num + 1
     
  if expected <= upper:
   result.append([expected, upper])

  return result
