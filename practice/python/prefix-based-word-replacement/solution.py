def prefix_based_word_replacement(roots: list[str], sentence: str):
  words = sentence.split(" ")
  outputs = []
  for word in words:
    for root in roots:
      if word.startswith(root):
        word = root
    outputs.append(word)
    
  return(" ".join(outputs))
  
