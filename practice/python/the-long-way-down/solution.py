def final_position(program):
  end = 0
  for line in program.splitlines():
    parts = line.strip().split()
    if not parts:
      continue
    direction = parts[0]
    level = int(parts[-1])
    if direction == "DOWN":
      level = -level
    end += level
  
  return end
