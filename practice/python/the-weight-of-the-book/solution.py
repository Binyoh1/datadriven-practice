def rank_asset_classes(holdings):
  values = {}
  for h in holdings:
    if h.get("market_value", None) is not None:
      values[h["asset_class"]] = values.get(h["asset_class"], 0) + h["market_value"]
  sorted_assets = sorted(values, key=lambda k: (-values[k], k))
  return {asset: rank for rank, asset in enumerate(sorted_assets, start=1)}
