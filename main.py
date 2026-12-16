"""Write the 2 A.M. bank text to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

TEXT = (
    "ALERT 2:06 AM: $89.99 emergency tuxedo for your cat. "
    "Balance: $31.20. He looks like he pays rent. He doesn't. "
    "At this rate, neither do you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
