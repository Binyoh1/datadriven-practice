def the_word_inventory(words: list[str]):
  counts = {}
  unique = []
  for word in words:
    counts[word] = counts.get(word, 0) + 1
    
  for word, count in counts.items():
    if count == 1:
      unique.append(word)
      
  return {"counts": counts, "unique": sorted(unique)}
  
