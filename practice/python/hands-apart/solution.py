def clock_angle(hour: int, minute: int) -> float:
  minute_angle = minute * 6
  hour_angle = ((hour % 12) * 30) + (0.5 * minute)
  angle = abs(hour_angle - minute_angle)
  min_angle = min(angle, 360.0 - angle)
  
  return min_angle
