import os
from pathlib import Path


ENTRY_TEXT = "Before calling any API, grep this repo or the installed package for its exact signature; if you can't find it, it doesn't exist, no matter how sure you feel—use what's there."


def write_entry():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


def main():
    write_entry()


if __name__ == "__main__":
    main()
