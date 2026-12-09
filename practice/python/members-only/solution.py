def filter_odd_digits(s: str) -> str:
  output = ""
  for char in s:
    if int(char) % 2 != 0:
      output += char
  
  return output
