def anagram_groups(words: list) -> list:
  group_dict = {}
  for word in sorted(words):
    split_word = tuple(sorted(word))
    if split_word not in group_dict:
      group_dict[split_word] = []
    group_dict[split_word].append(word)
    
  group_list = []
  for val in group_dict.values():
    group_list.append(val)
  
  return group_list
