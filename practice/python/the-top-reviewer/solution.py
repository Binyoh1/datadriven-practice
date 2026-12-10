def most_reviewed(restaurants: dict) -> str:
  max_reviews = max(len(v) for v in restaurants.values())
  valid = []
  for k, v in restaurants.items():
    if len(v) == max_reviews:
      valid.append(k)
  
  return sorted(valid)[0]
