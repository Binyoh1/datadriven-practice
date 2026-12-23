def sort_scores(players):
  sorted_players = sorted(players, key=lambda p: (-p[1], p[0]))  
  return sorted_players
