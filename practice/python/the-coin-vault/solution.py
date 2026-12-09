def make_change_greedy(amount: int, coins: list) -> int:
  def get_valid_coins(amount: int, coins: list) -> list:
    return [coin for coin in coins if coin <= amount]
  
  count = 0
  while amount > 0:
    valid_coins = get_valid_coins(amount, coins)
    if valid_coins:
      amount -= max(valid_coins)
      count += 1
    else:
      count = -1
      break
     
  return count
