"""Office-joke V3 entrypoint.

Writes one single-line office joke to $MAKEFUN_OUTPUT_DIR/entry.txt.
The joke must be UTF-8 text of 1 to 200 characters, one line, no more.
"""

import os

JOKE = (
    "My desk plant died on Monday and HR sent a condolence card. "
    "On Tuesday its replacement arrived with a name tag - Gerald. "
    "Gerald already has a parking space and a 1:1 with my manager. "
    "I have neither."
)


def main() -> None:
    # Gate check, mirroring the sealed scorer: UTF-8 text of 1 to 200
    # characters, not only white space, exactly one line.
    text = JOKE
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry length {len(text)} outside 1-200 characters")
    if text.strip() == "" or "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    # Self-check: what we wrote is byte-identical to what we meant.
    with open(path, "rb") as fh:
        if fh.read().decode("utf-8") != text:
            raise SystemExit("entry.txt does not match the joke")


if __name__ == "__main__":
    main()
