def find_palindromes(tokens):
  result = []
  for token in tokens:
    standardized = "".join([char.lower() for char in token if char.isalnum()])
    if standardized and standardized == standardized[::-1]:
      result.append(token)
  
  return result
