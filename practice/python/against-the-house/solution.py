def dice_roll_scoring(dice: list[int]):
  count_dict = {}
  for num in dice:
    count_dict[num] = count_dict.get(num, 0) + 1
    
  count_list = [val for val in count_dict.values()]
  
  scores = {
    5: 50,
    4: 40,
    (3, 2): 25,
  }
  
  if max(count_list) >= 4:
    return scores[max(count_list)]
  if count_list == [3, 2]:
    return scores[tuple(count_list)]
  
  return sum(dice)
