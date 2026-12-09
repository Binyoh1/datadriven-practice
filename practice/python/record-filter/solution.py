def filter_records(records: list[dict], criteria: dict) -> list[dict]:
  result = []
  for r in records:
    matches = True
    for key in criteria:
      if r.get(key) != criteria[key]:
        matches = False
        break
    if matches:
      result.append(r)

  return result
