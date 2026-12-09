def inverted_triangle(n: int) -> list[str]:
  asterisks = []
  while n > 0:
    asterisks.append("*" * n)
    n -= 1

  return asterisks
