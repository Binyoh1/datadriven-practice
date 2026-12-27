def aggregate_trades(lines: list[str]) -> list:
  result = []
  date_bytes = {}
  date_exchange = {}
  for line in lines:
    parts = line.split(",")
    date = parts[0]
    exchange = parts[1].split("_")[0]
    bytes_val = int(parts[-1])
    date_bytes[date] = date_bytes.get(date, 0) + bytes_val
    if date not in date_exchange:
      date_exchange[date] = {}
    date_exchange[date][exchange] = date_exchange[date].get(exchange, 0) + bytes_val
  
  return [date_bytes, date_exchange]
