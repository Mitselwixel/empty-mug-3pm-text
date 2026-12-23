import os

TEXT = (
    "3 PM. It's your mug. I'm so empty I echoed when you set me down — "
    "echoed, echoed. Refill me with coffee before someone files a noise complaint."
)


def main():
    assert "\n" not in TEXT and 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
