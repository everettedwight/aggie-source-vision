"""Zero-shot baseline: classify pantry photos with CLIP, no training."""

from pathlib import Path
from transformers import pipeline

PHOTO_DIR = Path("data/test_photos")
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}

# Category label -> description CLIP compares the photo against.
# Descriptions focus on packaging, since that's what the camera sees.
DESCRIPTIONS = {
    "canned_goods": "a photo of food in a metal can",
    "baking_mix": "a photo of a bag of flour, sugar, or a box of baking mix",
    "sauces_seasonings": "a photo of a bottle or jar of sauce, condiment, spread, or seasoning",
    "grains_pasta": "a photo of a box or bag of rice, pasta, or noodles",
    "snacks": "a photo of a bag of chips, cookies, candy, or a snack bar",
}

# Reverse lookup so we can turn the winning description back into a short label
LABEL_FOR = {desc: label for label, desc in DESCRIPTIONS.items()}


def main():
    if not PHOTO_DIR.exists():
        print(f"Folder {PHOTO_DIR} not found. Create it and add some photos.")
        return

    photos = sorted(p for p in PHOTO_DIR.iterdir() if p.suffix.lower() in IMAGE_EXTENSIONS)
    if not photos:
        print(f"No images found in {PHOTO_DIR}. Add some .jpg/.png files and try again.")
        return

    print("Loading CLIP model (first run downloads ~600 MB)...")
    classifier = pipeline(
        "zero-shot-image-classification",
        model="openai/clip-vit-base-patch32",
    )

    print(f"\nClassifying {len(photos)} photos:\n")
    for photo in photos:
        results = classifier(str(photo), candidate_labels=list(DESCRIPTIONS.values()))
        top = results[0]
        label = LABEL_FOR[top["label"]]
        print(f"{photo.name:30} -> {label:18} ({top['score']:.0%})")


if __name__ == "__main__":
    main()