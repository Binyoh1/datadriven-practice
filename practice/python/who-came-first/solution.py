def unique_in_order(items):
  output = []
  for item in items:
    if item not in output:
      output.append(item)
  return output
