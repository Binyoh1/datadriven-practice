def group_by_char_set(words: list[str]) -> list[list[str]]:
  matches = {}
  for word in words:
    chars = set([char for char in word])
    key = tuple(sorted(list(chars)))
    if key not in matches:
      matches[key] = []
    matches[key].append(word)

  return [val for val in matches.values()]
