#!/usr/bin/env python3
import json, sys, urllib.request

SPOOLMAN = "https://spoolman.drsdn.eu"
MOONRAKER = "http://127.0.0.1:7125"

fid = sys.argv[1]
url = f"{SPOOLMAN}/api/v1/spool?filament.id={fid}&allow_archived=false"
spools = json.load(urllib.request.urlopen(url, timeout=5))
if not spools:
    print(f"Keine aktive Spule für Filament SM{fid} gefunden")
    sys.exit(1)

# Mehrere Spulen desselben Filaments: die angebrochene (wenigste Restmenge) nehmen
spool = min(spools, key=lambda s: s.get("remaining_weight") if s.get("remaining_weight") is not None else 1e9)

req = urllib.request.Request(
    f"{MOONRAKER}/server/spoolman/spool_id",
    data=json.dumps({"spool_id": spool["id"]}).encode(),
    headers={"Content-Type": "application/json"},
    method="POST",
)
urllib.request.urlopen(req, timeout=5)
print(f"Aktive Spule: #{spool['id']} (Filament SM{fid}, {len(spools)} Spule(n))")