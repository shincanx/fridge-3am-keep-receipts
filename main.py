import os

# The fridge has been keeping notes all night.
TEXT = "you said 'just water' at 2:40. it's 3:07 and the cold pizza is down a slice. i keep receipts."


def main():
    assert 1 <= len(TEXT) <= 160  # sealed gate: 1-160 characters
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
