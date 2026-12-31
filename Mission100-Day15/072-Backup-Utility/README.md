# Backup Utility

AI-assisted learning example — independently completed student work nahi hai.

## Problem aur analogy
Folder ka compressed backup banana hai. School bag ki extra copy.

## What / Why / How
Yeh ek Bash command-line tool hai. Folder ka compressed backup banana hai. tar se archive banao aur temporary file ko final naam do.

## Prerequisites aur Ubuntu setup
Terminal, basic cd, files aur Bash variables. Ubuntu WSL mein:
```bash
sudo apt update
sudo apt install bash coreutils findutils gawk tar curl python3
```
Project folder mein terminal kholo. Koi pip package nahi chahiye.

## File tree
```text
072-Backup-Utility/
  main.sh
  test.sh
  sample.txt
  requirements.txt
  .gitignore
  README.md
```

## Run aur sample input/output
```bash
mkdir -p demo; echo hello > demo/note.txt; bash main.sh demo backups
```
Expected: backups/backup-XXXXXXXX.tar.gz (absolute path, random name)

## Code step by step
1. Shebang Bash select karta hai. `set -euo pipefail` errors ko ignore karne se bachata hai.
2. `$1` pehla argument hai; quotes spaces wale paths ko safe rakhte hain.
3. realpath path normalize karta hai; mktemp unique file banata hai; tar compress karta hai; trap temporary file clean karta hai.
4. Output terminal mein aata hai. Exit code zero success batata hai.

## Common errors
Backup ko source ke andar mat rakho. Argument missing ho to README ka run command dekho.

## Tests
`bash test.sh` temporary folder mein sample aur edge case check karta hai; PASS expected hai.

## Beginner se advanced upgrades
Checksum; restore verification; encrypted offsite backup.

## Interview questions
- Is tool ka input aur output kya hai? Upar sample dekho.
- Exit code kyun important hai? Doosra script success/failure decide kar sakta hai.
- realpath path normalize karta hai; mktemp unique file banata hai; tar compress karta hai; trap temporary file clean karta hai. Is operation ko bina code dekhe explain karo.

## Independent rebuild
Pehle sample output paper par likho. Phir blank main.sh mein input read karo, core command likho aur output format karo. Original se compare karo. Ek naya edge case test add karo.
