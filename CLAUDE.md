# Aggie Source Vision

Computer vision classifier for the Aggie Source Food Pantry at North Carolina A&T State University. Point a camera at a donated item and the app predicts its inventory category.

## Categories
Five labels, defined in docs/CATEGORIES.md:
- canned_goods
- baking_mix
- sauces_seasonings
- grains_pasta
- snacks

Rule priority: anything in a metal can is canned_goods, regardless of contents.

## Environment
- Windows, PowerShell (not bash): use PowerShell syntax for commands
- Python 3.13 in .venv (activate with .venv\Scripts\Activate.ps1)
- CPU-only PyTorch (torch 2.15.0+cpu); no GPU available locally
- Dependencies pinned in requirements.txt

## Project structure
- src/: Python source code
- data/: images (ignored by Git, never commit images or model files)
- docs/: labeling rules and notes
- notebooks/: experiments

## Plan and status
See the checklist in README.md. Update it when a step is finished.

## How to help me
- Write complete, working code
- Add short comments explaining non-obvious parts
- After changes, briefly summarize what you did and why
- Before committing, run git status and confirm only the intended files are staged
- Use small, focused commits with clear, descriptive messages
- Don't commit anything in data/ or any .pt/.pth model files