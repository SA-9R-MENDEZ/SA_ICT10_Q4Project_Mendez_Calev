import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# ── 10‑Ruby Class Activity Photos ──
# Replace image paths with actual photo filenames when exported
# e.g., photos[0]["path"] = "photos/field_trip.jpg"

photos = [
    {
        "title": "Nature Trail Field Trip",
        "caption": "We explored the forest trails\nand learned about local ecosystems.",
        "color": "#d9b1ff",
        "emoji": "🏕️",
        "category": "Field Trip"
    },
    {
        "title": "Soccer Tournament Day",
        "caption": "10-Ruby showed amazing teamwork\nat the inter-class soccer tournament!",
        "color": "#d0e0ff",
        "emoji": "⚽",
        "category": "Sports"
    },
    {
        "title": "Art Class Creations",
        "caption": "Our colorful artworks were displayed\nat the school hallway exhibit.",
        "color": "#e9e2f3",
        "emoji": "🎨",
        "category": "Arts"
    },
    {
        "title": "Museum Visit",
        "caption": "We visited the National Museum\nand explored Philippine history.",
        "color": "#e0d5ff",
        "emoji": "🏛️",
        "category": "Field Trip"
    },
    {
        "title": "Dance Festival",
        "caption": "Our class performed a folk dance\nroutine for the school festival.",
        "color": "#f3e5f5",
        "emoji": "💃",
        "category": "Arts"
    },
    {
        "title": "Science Lab Experiments",
        "caption": "Hands-on chemistry experiments —\nwe loved watching the reactions!",
        "color": "#e8eaf6",
        "emoji": "🔬",
        "category": "Science"
    },
    {
        "title": "Foundation Day",
        "caption": "Celebrating the school's anniversary\nwith parades and performances.",
        "color": "#f0e9ff",
        "emoji": "🎉",
        "category": "Events"
    },
    {
        "title": "Science Fair",
        "caption": "10-Ruby's hydroponics project\nbagged the Best Study award.",
        "color": "#e9e2f3",
        "emoji": "🌱",
        "category": "Science"
    },
]


def display_gallery(photos):
    """Display class activity photos in a matplotlib grid with captions,
       matching the 10‑Ruby purple‑pastel theme you used in the HTML pages."""

    cols = 4
    rows = (len(photos) + cols - 1) // cols

    # Use a soft pastel‑purple background similar to your site’s background
    fig, axes = plt.subplots(rows, cols, figsize=(18, rows * 5.5))
    fig.patch.set_facecolor("#f9d4ff")  # matches your HTML purple gradient

    # Flatten axes for easy indexing
    if rows == 1 and cols == 1:
        axes_flat = [axes]
    elif rows == 1 or cols == 1:
        axes_flat = axes.flatten()
    else:
        axes_flat = axes.flatten()

    for i, ax in enumerate(axes_flat):
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")

        if i < len(photos):
            photo = photos[i]

            # ── Photo placeholder (soft purple card) ──
            rect = mpatches.FancyBboxPatch(
                (0.05, 0.32), 0.9, 0.62,
                boxstyle="round,pad=0.025",
                facecolor=photo["color"],
                edgecolor="#9c27b0",  # main purple accent
                linewidth=2.5
            )
            ax.add_patch(rect)

            # Emoji centered in the card
            ax.text(0.5, 0.65, photo["emoji"],
                    ha="center", va="center",
                    fontsize=38, transform=ax.transAxes)

            # Category badge
            ax.text(0.5, 0.38,
                    f"[ {photo['category']} ]",
                    ha="center", va="top",
                    fontsize=9, color="#7b1fa2",
                    fontweight="bold", transform=ax.transAxes)

            # Title
            ax.text(0.5, 0.29,
                    photo["title"],
                    ha="center", va="top",
                    fontsize=10.5, color="#4a148c",
                    fontweight="bold", wrap=True,
                    transform=ax.transAxes)

            # Caption (italic, softer purple)
            ax.text(0.5, 0.12,
                    photo["caption"],
                    ha="center", va="top",
                    fontsize=8.5, color="#6a1b9a",
                    style="italic", wrap=True,
                    transform=ax.transAxes)

        else:
            # Empty cells still match the background
            ax.set_facecolor("#f9d4ff")


    # Title using the same purple‑pink style as your site headings
    fig.suptitle(
        "10-Ruby Class Highlights",
        fontsize=20, fontweight="bold",
        color="#9c27b0", y=0.935
    )

    plt.tight_layout(pad=3.0)
    plt.savefig(
        "gallery_output.png",
        dpi=150,
        bbox_inches="tight",
        facecolor="#f9d4ff"  # exact background from your HTML theme
    )
    print("✨ Gallery saved as gallery_output.png")
    plt.show()


# ── Print text summary (like your other pages) ──
print("=" * 60)
print("10-Ruby Class Activities")
print("=" * 60)

for i, photo in enumerate(photos, 1):
    # Clean line breaks for terminal printing
    clean_caption = photo["caption"].replace("\n", " ")
    print(f"  {i:>2}. [{photo['category']:<10}] {photo['title']}")
    print(f"       ↳ {clean_caption}")

print("=" * 60)
print(f"  Total photos: {len(photos)}")
print("=" * 60)

# Generate the matplotlib gallery
display_gallery(photos)
