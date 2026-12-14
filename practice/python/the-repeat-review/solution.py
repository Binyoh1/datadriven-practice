def most_frequent_review(store_reviews: dict[str, list[str]]) -> str:
  result = {}
  for review in store_reviews.values():
    review = set(review)
    for val in review:
      result[val] = result.get(val, 0) + 1
  most_common = sorted(result, key=lambda k: (-result[k], k))
  
  return most_common[0]
