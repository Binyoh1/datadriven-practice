def most_frequent_review(store_reviews: dict[str, list[str]]) -> str:
  result = {}
  for reviews in store_reviews.values():
    for val in set(reviews):
      result[val] = result.get(val, 0) + 1
  most_common = sorted(result, key=lambda k: (-result[k], k))
  
  return most_common[0]
