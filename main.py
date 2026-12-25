import os

TEXT = (
    "Fork-mash tuna with 150g Greek yogurt, lemon, chili crisp, diced "
    "cucumber; crown with a 90-sec microwave egg, soy, sesame. "
    "45g protein, creamy-spicy-crunchy, 4 minutes."
)


def main():
    assert 1 <= len(TEXT) <= 180
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
