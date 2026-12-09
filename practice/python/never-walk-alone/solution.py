def sequential_word_pairs(text: str) -> list[list]:
  texts = [t.strip() for t in text.split() if t.strip() != ""]
  pairs = []
  for i in range(len(texts) - 1):
    pairs.append([texts[i], texts[i+1]])
    
  return pairs
  
