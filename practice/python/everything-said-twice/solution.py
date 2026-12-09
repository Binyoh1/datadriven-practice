def word_counts(text: str) -> dict:
  text_list = text.strip().split()
  text_counts = {}
  for t in text_list:
    if t != "" and t not in text_counts:
      text_counts[t] = 0
  
  for t in text_counts:
    text_counts[t] = text_list.count(t)

  return text_counts
