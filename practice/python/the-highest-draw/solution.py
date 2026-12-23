def largest_arrangement(card):
  if not card:
    return 0
  n = len(card)
  card_list = [c for c in card]
  for i in range(n - 1):
    swapped = False
    for j in range(n - 1 - i):
      if card_list[j] < card_list[j+1]:
        card_list[j], card_list[j+1] = card_list[j+1], card_list[j]
        swapped = True
    if not swapped:
      break
  
  return int("".join(card_list))
