def final_position(program):
  if not program.strip("\n").strip(" "):
    return 0
  instructions = program.split("\n")
  end = 0
  for instruction in instructions:
    if not instruction:
      continue
    parts = instruction.strip().split(" ")
    direction = parts[0]
    level = int(parts[-1])
    if direction == "DOWN":
      level = -level
    end += level
  
  return end
