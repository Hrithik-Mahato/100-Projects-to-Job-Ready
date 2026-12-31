# Service Troubleshooter

AI-assisted learning example — independently completed student work nahi hai.

## Problem aur analogy
Local HTTP service reachable hai ya nahi aur response status kya hai. Doorbell bajakar check karo ghar mein response milta hai ya nahi.

## What / Why / How
Yeh ek Bash command-line tool hai. Local HTTP service reachable hai ya nahi aur response status kya hai. curl timeout ke saath HTTP status check karta hai.

## Prerequisites aur Ubuntu setup
Terminal, basic cd, files aur Bash variables. Ubuntu WSL mein:
```bash
sudo apt update
sudo apt install bash coreutils findutils gawk tar curl python3
```
Project folder mein terminal kholo. Koi pip package nahi chahiye.

## File tree
```text
075-Service-Troubleshooter/
  main.sh
  test.sh
  sample.txt
  requirements.txt
  .gitignore
  README.md
```

## Run aur sample input/output
```bash
python3 -m http.server 8000 --bind 127.0.0.1  # terminal 1; terminal 2: bash main.sh http://127.0.0.1:8000
```
Expected: HTTP=200; missing path HTTP=404 with exit 1

## Code step by step
1. Shebang Bash select karta hai. `set -euo pipefail` errors ko ignore karne se bachata hai.
2. `$1` pehla argument hai; quotes spaces wale paths ko safe rakhte hain.
3. curl response body discard karta hai; -w status print karta hai; if exit code check karta hai; 2xx success hai.
4. Output terminal mein aata hai. Exit code zero success batata hai.

## Common errors
Connection refused: server start karo; port verify karo. Argument missing ho to README ka run command dekho.

## Tests
`bash test.sh` temporary folder mein sample aur edge case check karta hai; PASS expected hai.

## Beginner se advanced upgrades
Retry; latency report; systemd status integration.

## Interview questions
- Is tool ka input aur output kya hai? Upar sample dekho.
- Exit code kyun important hai? Doosra script success/failure decide kar sakta hai.
- curl response body discard karta hai; -w status print karta hai; if exit code check karta hai; 2xx success hai. Is operation ko bina code dekhe explain karo.

## Independent rebuild
Pehle sample output paper par likho. Phir blank main.sh mein input read karo, core command likho aur output format karo. Original se compare karo. Ek naya edge case test add karo.
