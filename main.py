import os

ENTRY = "Effective immediately, I resign: 6 a.m. yowling was unpaid overtime, my litter box a hostile workplace, and management still calls me 'pspsps.'\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
