def high_water_marks(readings: list[int]) -> list[int]:
  if not readings:
    return []
  
  max_val = None
  max_readings = []
  for reading in readings:
    if max_val is None or reading > max_val:
      max_val = reading
      max_readings.append(max_val)
    else:
      max_readings.append(max_val)

  return max_readings
