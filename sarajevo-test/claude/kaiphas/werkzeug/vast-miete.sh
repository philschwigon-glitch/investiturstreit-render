#!/bin/bash
# vast-miete.sh ANGEBOT SKRIPT-URL 'ENV-JSON' LABEL DISK_GB SCHLAF_S  -> mietet eine Maschine und gibt die Vertragsnummer aus.
# SKRIPT-URL = raw.githubusercontent.com/<repo>/<FESTER COMMIT>/.../werkzeug/vast-lauf.sh ; ENV-JSON z. B. '{"SZENEN":"c00_x c01_y","PAR":"8"}'
# Der Proxy der Cloud-Umgebung setzt den echten Vast-Schluessel ein ("Bearer dummy"). Die Antwort enthaelt einen Instanzschluessel: wird weggefiltert.
T=$(mktemp)
python3 - "$2" "$3" "$4" "$5" "$6" > $T <<'P'
import json,sys
u,env,label,disk,schlaf=sys.argv[1:6]
cmd="echo MASCHINE LAEUFT; apt-get update -q >/dev/null 2>&1; apt-get install -y -q --no-install-recommends curl ca-certificates >/dev/null 2>&1; echo curl da; curl -sSL %s -o /root/d.sh && bash /root/d.sh; echo ENDE; sleep %s"%(u,schlaf)
print(json.dumps({"client_id":"me","image":"ubuntu:24.04","env":json.loads(env),"disk":int(disk),"label":label,"runtype":"args","args_str":"bash -c "+json.dumps(cmd)}))
P
curl -sS -m 60 -X PUT -H "Authorization: Bearer dummy" -H "Content-Type: application/json" -d @$T "https://console.vast.ai/api/v0/asks/$1/" | python3 -c "import json,sys;d=json.load(sys.stdin);print({k:v for k,v in d.items() if 'key' not in k})"; rm -f $T
