"""Save the Burnt Rice: write the three-step kitchen rescue entry."""

import os

ENTRY = (
    "1. Off heat now; pot on a damp towel 2 min to stop scorching, "
    "lid on—never stir.\n"
    "2. Spoon shallow layers into a wide bowl; stop 1 cm above tan, "
    "smoky grains—never scrape.\n"
    "3. Fork-fluff; drape a clean dry towel over it 5 min to absorb "
    "burnt smell, then serve fluffy.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
