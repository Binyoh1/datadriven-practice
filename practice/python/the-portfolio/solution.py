def rank_hosts(listings: list[dict]) -> list[dict]:
  host_beds = {}
  for l in listings:
    name = l["host_name"]
    if name not in host_beds:
      host_beds[name] = 0
    host_beds[name] += l["beds"]
    
  hosts = []
  for name, beds in host_beds.items():
    hosts.append({
      "host_name": name,
      "total_beds": beds
    })
    
  standings = sorted(hosts, key=lambda x: (-x["total_beds"], x["host_name"]))
  prev_beds = None
  current_rank = 0
  for i, host in enumerate(standings):
    if host["total_beds"] != prev_beds:
      current_rank += 1
      prev_beds = host["total_beds"]
    host["rank"] = current_rank
    
  return standings
  
