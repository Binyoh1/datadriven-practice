def group_averages(data):
  values = {}
  result = {}
  for name, val in data:
    values[name] = values.get(name, []) + [val]
  
  for key, val in values.items():
    result[key] = result.get(key, 0) + (sum(val) / len(val))

  return result
