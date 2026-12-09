def high_water_marks(readings: list) -> list:
  max_temps = []
  max_val = None
  for reading in readings:
    if max_val is None or max_val < reading:
      max_val = reading
    max_temps.append(max_val) 

  return max_temps
