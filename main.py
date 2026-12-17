import os

ENTRY = """1. Off the heat, set pot in cold water 2 minutes, lid ajar; don't stir or smoke climbs.
2. With a clean spoon, lift pale rice into a wide bowl, leaving 2cm buffer above scorch.
3. Lay a damp towel over bowl 5 minutes, then fluff; towel takes smoke, grains stay separate."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
