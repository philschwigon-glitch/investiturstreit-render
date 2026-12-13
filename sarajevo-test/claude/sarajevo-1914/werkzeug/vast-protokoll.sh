#!/bin/bash
# vast-protokoll.sh ID [zeilen] : Protokoll einer Vast-Maschine holen (Zeilen werden von Vast auf 500 Zeichen gekuerzt).
u=$(curl -sS -m 30 -X PUT -H "Authorization: Bearer dummy" -H "Content-Type: application/json" -d "{\"tail\":\"${2:-60}\"}" "https://console.vast.ai/api/v0/instances/request_logs/$1/" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d.get('result_url') or d)")
timeout 8 tail -f /dev/null; curl -sS -m 30 "$u" | tail -${2:-60}
