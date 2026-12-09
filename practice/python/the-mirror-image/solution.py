def reverse_string_iterative(s: str) -> str:
  chars = list(s)
  start = 0
  end = len(chars) - 1
  while start < end:
    chars[start], chars[end] = chars[end], chars[start]
    start += 1
    end -= 1
  result = "".join(chars)
  return result
