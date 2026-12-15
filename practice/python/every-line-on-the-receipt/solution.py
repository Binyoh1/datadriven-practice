def flatten_transactions(events: list[dict]) -> list[dict]:
  result = []
  for event in events:
    store_id = event.get("store_id")
    timestamp = event.get("timestamp")
    for item in event.get("items"):
      result.append({
        "store_id": store_id,
        "item_name": item.get("item_name"),
        "timestamp": timestamp,
        "item_price": item.get("item_price")
      })

  return result
