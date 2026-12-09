def string_to_number_mapping(s: str) -> dict:
  s_dict = {}
  
  for idx, char in enumerate(s):
    if char not in s_dict:
      s_dict[char] = idx

  return s_dict
