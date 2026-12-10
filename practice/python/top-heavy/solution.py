def inverted_triangle(n: int) -> list[str]:
  asterisk = []
  while n > 0:
    asterisk.append("*" * n)
    n -= 1
  return asterisk
