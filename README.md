# Aggie Source Vision

A computer vision tool that classifies food pantry donations into inventory categories, built for the **Aggie Source Food Pantry** at North Carolina A&T State University.

## Why

Volunteers at Aggie Source sort and log donated items by hand. The goal of this project is to make that process faster and more consistent: point a camera at an item, and the app tells you which category it belongs to.

## Categories

The model sorts items into five categories:

| Category | Label | Examples |
|----------|-------|----------|
| Canned Goods | `canned_goods` | Canned soup, vegetables, beans |
| Baking Mix | `baking_mix` | Flour, sugar, pancake mix |
| Sauces & Seasonings | `sauces_seasonings` | Ketchup, peanut butter, jarred sauce |
| Grains & Pasta | `grains_pasta` | Rice, boxed pasta, ramen |
| Snacks | `snacks` | Chips, cookies, cereal, granola bars |

Full labeling rules and edge cases are in [docs/CATEGORIES.md](docs/CATEGORIES.md).

## Approach

1. **Baseline:** Test a pretrained zero-shot model (CLIP) to see how well it classifies pantry items with no training.
2. **Custom model:** Collect photos of real pantry items and fine-tune a small image classifier (e.g., MobileNet) with PyTorch.
3. **Evaluation:** Measure accuracy and use a confusion matrix to find which categories get mixed up.
4. **App:** Build a simple camera-based web app volunteers can use during intake.

## Project Structure

```
aggie-source-vision/
├── data/          # Images (not tracked in Git)
├── docs/          # Labeling rules and project notes
├── notebooks/     # Experiments and exploration
├── src/           # Source code
└── README.md
```

## Setup

Requires Python 3.11+.

```bash
git clone https://github.com/everettedwight/aggie-source-vision.git
cd aggie-source-vision
python -m venv .venv
.venv\Scripts\Activate.ps1      # Windows
# source .venv/bin/activate     # Mac/Linux
```

## Status

🚧 **In progress.** Currently setting up the environment and planning data collection.

- [x] Define categories and labeling rules
- [ ] Set up Python environment
- [ ] Run zero-shot baseline
- [ ] Collect and label dataset
- [ ] Train custom classifier
- [ ] Build camera web app
- [ ] Pilot at the pantry

## Author

**Everette Dwight**, Computer Science (Biology minor), North Carolina A&T State University