# Mission 100 — GitHub to Job Ready

**100 learning projects • 20 days • 17 December 2026 – 5 January 2027**

## About this repository

I am pursuing the BS in Data Science and Applications at IIT Madras. This repository is my structured software development learning library, designed to help me prepare for entry-level IT roles after my Programming Diploma.

The initial examples are AI-assisted learning materials prepared while I focus on college exams. My goal is to understand, test, modify and independently rebuild them. Availability of a project here does not mean I have mastered it or independently authored it.

**Learning philosophy:** Don't collect 100 projects. Collect the knowledge required to build 100 projects.

## Target roles

| Priority | Roles |
|---|---|
| Primary | Full Stack Developer Intern, Software Engineer Intern, Backend Developer Intern, Python Developer Intern, Software Developer Trainee |
| Alternative | Data Analyst Intern, Implementation Engineer Intern, Technical Support Engineer Trainee |
| Exploratory | Cloud / DevOps Intern, Data Engineer Intern |

## Navigate the repository

- [ROADMAP.md](ROADMAP.md) — complete 20-day curriculum and 100 planned projects.
- [PROGRESS.md](PROGRESS.md) — preparation, publication and independent learning tracker.
- [Day 01 — Python Fundamentals](100-Proects-to-Job-Ready/Mission100-Day01/README.md) — first five projects (extract and rename the supplied Day 01 folder first).

## Repository structure

```text
100-Projects-to-Job-Ready/
├── README.md
├── ROADMAP.md
├── PROGRESS.md
├── Day-01-Python-Fundamentals/
│   ├── README.md
│   ├── 001-Smart-Calculator/
│   ├── 002-Student-Grade-Calculator/
│   ├── 003-Electricity-Bill-Generator/
│   ├── 004-ATM-Simulator/
│   └── 005-Expense-Tracker-CLI/
└── ... (Days 02–20 as delivered)
```

## Development environment

- Primary OS: Windows 11; editor: VS Code; terminal: PowerShell.
- Secondary environment: Ubuntu via WSL; terminal: Bash.
- Git and GitHub for version control.
- Install Python, Node.js, databases or other tools as required by each project. Follow the individual README; not every project needs every tool.

### Run the first project

From the repository root, on Windows PowerShell:

```powershell
cd Day-01-Python-Fundamentals/001-Smart-Calculator
python main.py
python -m unittest -v
```

On Ubuntu WSL:

```bash
cd Day-01-Python-Fundamentals/001-Smart-Calculator
python3 main.py
python3 -m unittest -v
```

## How I will learn after exams

1. Problem samjho: app kis problem ko solve karta hai?
2. README padho: What, Why, How aur real-life example.
3. Code run karo, expected output se compare karo aur tests chalao.
4. Code mein ek change karo aur predict karo output kya hoga.
5. Bina solution dekhe khud rebuild karo.
6. Interview questions explain karo aur PROGRESS.md update karo.

Each project should contain runnable source, a simple Roman Hinglish README, setup instructions, examples, tests where appropriate, and independent rebuild challenges. Advanced extensions are not implemented unless explicitly documented.

## Portfolio strategy

After independent practice, select a few strong projects, add meaningful improvements, test them and document design decisions. Showcase only skills and contributions I can demonstrate honestly. Never commit API keys, credentials, personal data or real secrets.

## Current status

Day 01 package is available locally; publication and independent learning have not been verified. See [PROGRESS.md](PROGRESS.md) for the detailed record.
