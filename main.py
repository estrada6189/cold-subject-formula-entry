import os

TEXT = "Formula: [Name], saw your [broken detail] — cost you [number] [calls] this week? | Example: Jon, saw your 404 demo link — cost you 6 calls this week?"


def main():
    assert TEXT.strip(), "TEXT must not be blank"
    assert "\n" not in TEXT and "\r" not in TEXT, "TEXT must be single-line"
    assert 1 <= len(TEXT) <= 280, "TEXT must be 1-280 chars"
    assert len(TEXT.split()) <= 38, "TEXT must be <=38 words"
    assert "Formula:" in TEXT and "Example:" in TEXT, "TEXT needs formula and example"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
