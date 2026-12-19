import os

TEXT = (
    "90g breadcrumb-coarse coffee, 540g cold water (1:6). "
    "Secret: wet with 100g, rest 10min, add rest. "
    "Lid, fridge 14h, gravity paper-filter. "
    "Serve 1:1.5 over ice—sweet, never bitter."
)


def main():
    out = os.environ.get("ENTRY_OUT") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    if os.path.isdir(out) or not out.endswith(".txt"):
        out = os.path.join(out, "entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
