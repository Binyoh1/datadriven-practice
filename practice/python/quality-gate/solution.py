def first_failing_reading(readings):
  spec_index = -1
  for index, reading in enumerate(readings):
    if reading <= 0:
      spec_index = index
      break
    
  return spec_index
