def largest_arrangement(card):
  if not card:
    return 0
  
  sorted_card = sorted(card, reverse=True)  
  return int("".join(sorted_card))
