def run_length_encoding(s: str):
  if not s:
    return ""
  
  result = ""
  count = 1
  
  for i in range(len(s) - 1):
    if s[i] == s[i+1]:
      count += 1
    else:
      result += f"{s[i]}{count}"
      count = 1
  result += f"{s[-1]}{count}"
  
  return result
