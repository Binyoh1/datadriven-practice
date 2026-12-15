def price_tiers(prices):
  result = {}
  for item, price in prices.items():
    if price < 10:
      result[item] = "low"
    elif price < 50:
      result[item] = "mid"
    else:
      result[item] = "high"
  
  return result
