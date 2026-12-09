def compress(s: str) -> str:
  if not s:
    return ""
  
  result = ""
  count = 1
  for i in range(len(s) - 1):
    if s[i] == s[i+1]:
      count += 1
    else:
      result += s[i] + str(count)
      count = 1
  result += s[-1] + str(count)
  result = result.replace("1", "")
  
  if len(result) >= len(s):
    return s
  
  return result
