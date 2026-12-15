def price_tiers(prices):
  result = {}
  for key in prices:
    if prices[key] < 10:
      result[key] = "low"
    elif prices[key] < 50:
      result[key] = "mid"
    else:
      result[key] = "high"
  
  return result
