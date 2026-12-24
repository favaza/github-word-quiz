# GitHub Word Quiz

A small Python game with five questions about GitHub words. Use it to practise copying a project from
GitHub to your Windows PC and running it. It is free and needs no GitHub account, key or AI.

## Copy it to your PC

You need Git and Python 3.11 or newer. Open PowerShell and run these one at a time:

```powershell
git clone https://github.com/favaza/github-word-quiz.git
cd github-word-quiz
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

## Run it

```powershell
.venv\Scripts\python -m pytest
.venv\Scripts\python quiz.py --demo
.venv\Scripts\python quiz.py
```

The first command runs the tests, the second plays by itself, and the third is the real quiz.

## Change it, and see what Git does

1. Open `data/welcome.txt`, change the text and save it.
2. See which file you changed, and what is different:

```powershell
git status
git diff
```

3. Put the original text back:

```powershell
git restore data/welcome.txt
```

4. Get updates from GitHub:

```powershell
git pull
```

## What you should see

| Command | Message |
|---|---|
| `git status`, before a change | `nothing to commit, working tree clean` |
| `git status`, after a change | `modified:   data/welcome.txt` |
| `git diff` | The old line starts with `-` and the new line starts with `+` |
| `git pull`, when nothing is new | `Already up to date.` |

## Files

| File | Job |
|---|---|
| `quiz.py` | The game |
| `data/questions.json` | The questions and answers |
| `data/welcome.txt` | The first line that the game shows |
| `tests/` | Checks that the game works |
| `prompts/` | Questions to ask Claude about any project you clone |

More help is in `INSTALLATION.md`. The licence is MIT: you may use, change and share this project.
