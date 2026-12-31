# System Health Monitor

AI-assisted learning example — independently completed student work nahi hai.

## Problem aur analogy
Computer ki RAM, disk aur CPU load ka snapshot chahiye. Doctor jaise computer ka checkup.

## What / Why / How
Yeh ek Bash command-line tool hai. Computer ki RAM, disk aur CPU load ka snapshot chahiye. /proc se memory aur load padho; df se disk percentage nikalo.

## Prerequisites aur Ubuntu setup
Terminal, basic cd, files aur Bash variables. Ubuntu WSL mein:
```bash
sudo apt update
sudo apt install bash coreutils findutils gawk tar curl python3
```
Project folder mein terminal kholo. Koi pip package nahi chahiye.

## File tree
```text
071-System-Health-Monitor/
  main.sh
  test.sh
  sample.txt
  requirements.txt
  .gitignore
  README.md
```

## Run aur sample input/output
```bash
bash main.sh /proc .
```
Expected: RAM_USED=60% aur LOAD_1M=0.25 fixture mein; disk value machine par depend karti hai.

## Code step by step
1. Shebang Bash select karta hai. `set -euo pipefail` errors ko ignore karne se bachata hai.
2. `$1` pehla argument hai; quotes spaces wale paths ko safe rakhte hain.
3. awk fields $2 se numbers leta hai; read loadavg ka pehla number leta hai; df -P disk usage deta hai.
4. Output terminal mein aata hai. Exit code zero success batata hai.

## Common errors
Load average CPU percentage nahi hai. Argument missing ho to README ka run command dekho.

## Tests
`bash test.sh` temporary folder mein sample aur edge case check karta hai; PASS expected hai.

## Beginner se advanced upgrades
Threshold warning; CSV history; scheduled monitoring.

## Interview questions
- Is tool ka input aur output kya hai? Upar sample dekho.
- Exit code kyun important hai? Doosra script success/failure decide kar sakta hai.
- awk fields $2 se numbers leta hai; read loadavg ka pehla number leta hai; df -P disk usage deta hai. Is operation ko bina code dekhe explain karo.

## Independent rebuild
Pehle sample output paper par likho. Phir blank main.sh mein input read karo, core command likho aur output format karo. Original se compare karo. Ek naya edge case test add karo.
