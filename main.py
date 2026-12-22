"""Write the one-line pajamas excuse entry to entry.txt and print it."""

import os

ENTRY = "My pajamas have seniority now: they survived the coffee spill, the Zoom call, and the delivery guy, so demoting them before dinner would be disrespectful."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
