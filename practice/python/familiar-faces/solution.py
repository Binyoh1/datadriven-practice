def count_good_pairs(nums: list) -> int:
  nums_dict = {}

  for num in nums:
    nums_dict[num] = nums_dict.get(num, 0) + 1
  
  pair_count = sum([(val * (val-1)//2) for val in nums_dict.values() if val !=1])
  
  return pair_count
