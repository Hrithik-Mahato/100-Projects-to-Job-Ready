# Server Log Analyzer

AI-assisted learning example — independently completed student work nahi hai.

## Problem aur analogy
HTTP logs mein status aur failed requests count karna hai. Attendance register mein absent students count karna.

## What / Why / How
Yeh ek Bash command-line tool hai. HTTP logs mein status aur failed requests count karna hai. awk status field select karta hai; sort aur uniq counts banate hain.

## Prerequisites aur Ubuntu setup
Terminal, basic cd, files aur Bash variables. Ubuntu WSL mein:
```bash
sudo apt update
sudo apt install bash coreutils findutils gawk tar curl python3
```
Project folder mein terminal kholo. Koi pip package nahi chahiye.

## File tree
```text
073-Server-Log-Analyzer/
  main.sh
  test.sh
  sample.log
  requirements.txt
  .gitignore
  README.md
```

## Run aur sample input/output
```bash
bash main.sh sample.log
```
Expected: 200 2; 404 1; 500 1; FAILED=2 (alag lines)

## Code step by step
1. Shebang Bash select karta hai. `set -euo pipefail` errors ko ignore karne se bachata hai.
2. `$1` pehla argument hai; quotes spaces wale paths ko safe rakhte hain.
3. awk $3 status leta hai; sort same status paas lata hai; uniq -c adjacent repeats count karta hai.
4. Output terminal mein aata hai. Exit code zero success batata hai.

## Common errors
Yeh simplified METHOD PATH STATUS format hai, Apache combined format nahi. Argument missing ho to README ka run command dekho.

## Tests
`bash test.sh` temporary folder mein sample aur edge case check karta hai; PASS expected hai.

## Beginner se advanced upgrades
Real log parser; time filter; alert threshold.

## Interview questions
- Is tool ka input aur output kya hai? Upar sample dekho.
- Exit code kyun important hai? Doosra script success/failure decide kar sakta hai.
- awk $3 status leta hai; sort same status paas lata hai; uniq -c adjacent repeats count karta hai. Is operation ko bina code dekhe explain karo.

## Independent rebuild
Pehle sample output paper par likho. Phir blank main.sh mein input read karo, core command likho aur output format karo. Original se compare karo. Ek naya edge case test add karo.
