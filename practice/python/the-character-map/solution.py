def the_character_map(records):
  result = {}
  for channel, byte_amount in records:
    result[channel] = result.get(channel, 0) + byte_amount

  return result
