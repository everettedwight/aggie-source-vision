# Inventory Categories

Labeling rules for the Aggie Source Food Pantry classifier. Every photo in the
dataset gets exactly one of the five labels below.

## How to Decide

Apply these rules **in order**. The first one that fits wins.

1. **Is it in a can?** → Canned Goods (no matter what's inside)
2. **Is it a sauce, condiment, spread, or seasoning?** → Sauces & Seasonings
3. **Is it an ingredient used for baking?** → Baking Mix
4. **Is it a grain, pasta, or noodle?** → Grains & Pasta
5. **Is it eaten as a snack?** → Snacks
6. **None of the above?** → Not Covered (don't photograph it for the dataset)

---

## Canned Goods
`canned_goods`

- **Definition:** Any item packaged in a metal can, regardless of contents.
  This matches how the pantry reports inventory.
- **Examples:** Canned soup, canned pasta sauce, canned vegetables, canned fruit, canned beans

## Baking Mix
`baking_mix`

- **Definition:** Dry ingredients and mixes used for baking or cooking from scratch.
- **Examples:** Flour, sugar, pancake mix, cake mix, boxed milk

## Sauces & Seasonings
`sauces_seasonings`

- **Definition:** Condiments, sauces, spreads, and seasonings in bottles, jars,
  squeeze containers, or shakers (but not cans).
- **Examples:** Ketchup, grape jelly, peanut butter, jarred pasta sauce, seasoning shakers

## Grains & Pasta
`grains_pasta`

- **Definition:** Rice, pasta, noodles, and other grains, usually in boxes,
  bags, or cups.
- **Examples:** Rice, boxed pasta, ramen, instant noodle cups, oatmeal

## Snacks
`snacks`

- **Definition:** Ready-to-eat foods that don't need cooking or preparation.
- **Examples:** Chips, cookies, candy, cereal, granola bars

---

## Edge Cases

| Item | Category | Reason |
|------|----------|--------|
| Canned soup | Canned Goods | Comes in a can |
| Canned pasta sauce | Canned Goods | Comes in a can (Rule 1 beats Rule 2) |
| Jarred pasta sauce | Sauces & Seasonings | Sauce, not in a can |
| Peanut butter | Sauces & Seasonings | Spread |
| Cereal | Snacks | Ready to eat without cooking |
| Ramen / instant noodle cups | Grains & Pasta | Noodles |
| Oatmeal packets | Grains & Pasta | Grain |
| Granola bars | Snacks | Ready to eat |
| Pancake mix | Baking Mix | Baking ingredient |
| Flour | Baking Mix | Baking ingredient |

## Not Covered

These items are outside the five categories and aren't part of the dataset:

- Toiletries and hygiene products
- Drinks (juice, water, soda)
- *(add others as you find them)*