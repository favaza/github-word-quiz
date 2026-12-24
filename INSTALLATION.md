# Installation (Windows 11)

## What you need

Open PowerShell and check both programs:

```powershell
git --version
python --version
```

| Missing | Get it from |
|---|---|
| Git | https://git-scm.com/install/windows |
| Python 3.11 or newer | https://www.python.org/downloads/ |

Open a new PowerShell window after installing.

## Copy and run the project

Follow `README.md`. If you have the ZIP file instead, extract it, open PowerShell in its folder and start
at `python -m venv .venv`. A ZIP has no history, so the Git commands work only in a clone.

## Problems

| Message | What to do |
|---|---|
| git is not recognized | Install Git, then open a new PowerShell window |
| destination path already exists and is not an empty directory | You already cloned it. Run `cd github-word-quiz` |
| not a git repository | Go into the project folder first |
| No such file or directory: requirements.txt | Go into the project folder first |

## Before you run any project from the internet

Read its README, look at the code and the packages it installs, and check who made it. If you do not trust
it, do not run it.
