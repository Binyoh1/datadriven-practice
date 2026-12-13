def find_sequels(titles: list[str]) -> list[str]:
  sequels = []
  for t1 in titles:
    for t2 in titles:
      if t1 != t2 and t1 in t2 and t2 not in sequels:
        sequels.append(t2)
        
  return sorted(sequels, key=titles.index)
  
