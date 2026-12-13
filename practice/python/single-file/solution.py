def flatten(feed: list) -> list:
  result = []
  for f in feed:
    if isinstance(f, list):
      result.extend(flatten(f))
    else:
      result.append(f)
      
  return result
  
