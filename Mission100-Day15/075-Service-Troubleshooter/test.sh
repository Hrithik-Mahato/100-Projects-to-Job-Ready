#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp main.sh "$work/"
cd "$work"
python3 - <<'INNER'
import http.server, threading, subprocess
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),http.server.SimpleHTTPRequestHandler)
t=threading.Thread(target=s.serve_forever,daemon=True);t.start()
u=f'http://127.0.0.1:{s.server_port}'
try:
 r=subprocess.run(['bash','main.sh',u],capture_output=True,text=True); assert r.returncode==0 and r.stdout.strip()=='HTTP=200',r
 r=subprocess.run(['bash','main.sh',u+'/missing-xyz'],capture_output=True,text=True); assert r.returncode==1 and r.stdout.strip()=='HTTP=404',r
finally:
 s.shutdown();s.server_close()
INNER
echo PASS
