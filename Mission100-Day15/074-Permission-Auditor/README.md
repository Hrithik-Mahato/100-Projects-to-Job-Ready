# File Permission Auditor

AI-assisted learning example — independently completed student work nahi hai.

## Problem aur analogy
World-writable regular files identify karni hain bina permissions badle. Check karo kaunsi almari sabke liye khuli hai.

## What / Why / How
Yeh ek Bash command-line tool hai. World-writable regular files identify karni hain bina permissions badle. find -perm -0002 se others-write bit check karo.

## Prerequisites aur Ubuntu setup
Terminal, basic cd, files aur Bash variables. Ubuntu WSL mein:
```bash
sudo apt update
sudo apt install bash coreutils findutils gawk tar curl python3
```
Project folder mein terminal kholo. Koi pip package nahi chahiye.

## File tree
```text
074-Permission-Auditor/
  main.sh
  test.sh
  sample.txt
  requirements.txt
  .gitignore
  README.md
```

## Run aur sample input/output
```bash
mkdir -p demo; touch demo/open; chmod 666 demo/open; bash main.sh demo
```
Expected: 666 demo/open

## Code step by step
1. Shebang Bash select karta hai. `set -euo pipefail` errors ko ignore karne se bachata hai.
2. `$1` pehla argument hai; quotes spaces wale paths ko safe rakhte hain.
3. find regular files choose karta hai; -perm -0002 others write bit check karta hai; printf mode aur path print karta hai.
4. Output terminal mein aata hai. Exit code zero success batata hai.

## Common errors
Permission denied aaye to accessible folder choose karo; sudo zaruri nahi. Argument missing ho to README ka run command dekho.

## Tests
`bash test.sh` temporary folder mein sample aur edge case check karta hai; PASS expected hai.

## Beginner se advanced upgrades
Owner checks; NUL-safe machine report; policy exceptions.

## Interview questions
- Is tool ka input aur output kya hai? Upar sample dekho.
- Exit code kyun important hai? Doosra script success/failure decide kar sakta hai.
- find regular files choose karta hai; -perm -0002 others write bit check karta hai; printf mode aur path print karta hai. Is operation ko bina code dekhe explain karo.

## Independent rebuild
Pehle sample output paper par likho. Phir blank main.sh mein input read karo, core command likho aur output format karo. Original se compare karo. Ek naya edge case test add karo.
