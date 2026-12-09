def portfolio_profit_calculator(prices: dict[str, float], purchases: list[list]):
  latest_date = max(prices)
  latest_price = prices[latest_date]
  gain = 0
  for purchase_date, qty in purchases:
    gain += qty * (latest_price - prices[purchase_date])
    
  return gain
