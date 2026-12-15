def check_all_before(s: str, a: str, b: str) -> bool:
  result = True
  for i in range(len(s) - 1):
    if s[i+1] == "a" and s[i] == "b":
      result = False
      break
  
  return result
